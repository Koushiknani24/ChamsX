"use strict";
/* POST /api/contact — CHAMSX enquiry endpoint (Vercel Node.js function).
 *
 * Sends two emails through the Resend API:
 *   1. the enquiry to the CHAMSX inbox (CONTACT_TO), with the visitor as reply-to;
 *   2. an acknowledgement to the visitor.
 * The internal email is the record of the enquiry: success is reported only once Resend has accepted it.
 * If only the acknowledgement fails, the enquiry is kept, the visitor is told, and an operational log line is written.
 *
 * Environment variables (set in Vercel, never in the repository):
 *   RESEND_API_KEY   required. Resend API key.
 *   CONTACT_TO       required. Inbox that receives enquiries, e.g. chamsx.official@gmail.com
 *   CONTACT_FROM     sender on a domain verified in Resend, e.g. "CHAMSX <hello@your-domain>".
 *                    Defaults to Resend's test sender, which can only deliver to the Resend account's own address.
 *   ALLOWED_ORIGINS  optional comma-separated list of allowed Origin values (defaults to the site's own host).
 */

const { validate, reference, internalEmail, acknowledgementEmail } = require("./_lib/enquiry");

const RESEND_URL = "https://api.resend.com/emails";
const DEFAULT_FROM = "CHAMSX <onboarding@resend.dev>";
const WINDOW_MS = 10 * 60 * 1000;
const MAX_PER_WINDOW = 5;
const hits = new Map(); // best-effort per-instance rate limit (see README for durable options)

function clientIp(req) {
  const fwd = String(req.headers["x-forwarded-for"] || "").split(",")[0].trim();
  return fwd || String(req.headers["x-real-ip"] || "") || (req.socket && req.socket.remoteAddress) || "unknown";
}

function rateLimited(ip, now) {
  const list = (hits.get(ip) || []).filter((t) => now - t < WINDOW_MS);
  if (list.length >= MAX_PER_WINDOW) { hits.set(ip, list); return true; }
  list.push(now); hits.set(ip, list);
  if (hits.size > 5000) for (const [k, v] of hits) if (!v.some((t) => now - t < WINDOW_MS)) hits.delete(k);
  return false;
}

function originAllowed(req) {
  const origin = req.headers.origin;
  if (!origin) return true; // same-origin form posts from some browsers, server-to-server tests
  const allowed = (process.env.ALLOWED_ORIGINS || "").split(",").map((s) => s.trim()).filter(Boolean);
  if (allowed.length) return allowed.includes(origin);
  try { return new URL(origin).host === req.headers.host; } catch (e) { return false; }
}

async function readBody(req) {
  if (req.body && typeof req.body === "object") return req.body;
  if (typeof req.body === "string") return JSON.parse(req.body || "{}");
  let raw = "";
  for await (const chunk of req) { raw += chunk; if (raw.length > 20000) throw Object.assign(new Error("too large"), { status: 413 }); }
  return JSON.parse(raw || "{}");
}

async function sendEmail(apiKey, payload, idempotencyKey, fetchImpl) {
  const res = await fetchImpl(RESEND_URL, {
    method: "POST",
    headers: { Authorization: `Bearer ${apiKey}`, "Content-Type": "application/json", "Idempotency-Key": idempotencyKey },
    body: JSON.stringify(payload),
  });
  let json = {};
  try { json = await res.json(); } catch (e) { /* non-JSON error body */ }
  return { ok: res.ok && Boolean(json.id), status: res.status, id: json.id || null, error: json.name || json.message || null };
}

function send(res, status, body) {
  res.statusCode = status;
  res.setHeader("Content-Type", "application/json; charset=utf-8");
  res.setHeader("Cache-Control", "no-store");
  res.end(JSON.stringify(body));
}

function log(level, event, fields) {
  // Structured, minimal: reference and email IDs only, never names, addresses or message content.
  const line = JSON.stringify(Object.assign({ at: new Date().toISOString(), svc: "contact", event }, fields));
  if (level === "error") console.error(line); else console.log(line);
}

async function handler(req, res, deps) {
  const fetchImpl = (deps && deps.fetch) || globalThis.fetch;
  const now = (deps && deps.now) || Date.now;

  if (req.method === "OPTIONS") { res.setHeader("Allow", "POST, OPTIONS"); return send(res, 204, {}); }
  if (req.method !== "POST") { res.setHeader("Allow", "POST, OPTIONS"); return send(res, 405, { ok: false, message: "Method not allowed." }); }
  if (!String(req.headers["content-type"] || "").includes("application/json")) return send(res, 415, { ok: false, message: "Send JSON." });
  if (!originAllowed(req)) return send(res, 403, { ok: false, message: "Forbidden." });

  const apiKey = process.env.RESEND_API_KEY, to = process.env.CONTACT_TO;
  if (!apiKey || !to) { log("error", "not_configured", { missing: [!apiKey && "RESEND_API_KEY", !to && "CONTACT_TO"].filter(Boolean) }); return send(res, 503, { ok: false, message: "The enquiry service is not configured yet." }); }

  if (rateLimited(clientIp(req), now())) { log("info", "rate_limited", {}); return send(res, 429, { ok: false, message: "Too many enquiries. Please try again later." }); }

  let body;
  try { body = await readBody(req); } catch (e) { return send(res, e.status || 400, { ok: false, message: "Invalid request." }); }

  const v = validate(body);
  if (!v.ok) return send(res, 400, { ok: false, message: "Please check the highlighted fields.", fields: v.fields });

  const d = v.data;
  const ref = reference(d.submissionId, new Date(now()));
  if (v.spam) { log("info", "spam_dropped", { ref }); return send(res, 200, { ok: true, reference: ref, confirmationSent: false }); }

  const from = process.env.CONTACT_FROM || DEFAULT_FROM;
  const when = new Date(now()).toLocaleString("en-IN", { timeZone: "Asia/Kolkata", dateStyle: "medium", timeStyle: "short" }) + " IST";
  const idem = d.submissionId || ref;

  const internal = internalEmail(d, ref, when);
  let r1;
  try {
    r1 = await sendEmail(apiKey, { from, to: to.split(",").map((s) => s.trim()).filter(Boolean), reply_to: d.email, subject: internal.subject, html: internal.html, text: internal.text,
      tags: [{ name: "type", value: "enquiry_internal" }] }, `enquiry-${idem}-internal`, fetchImpl);
  } catch (e) { r1 = { ok: false, status: 0, error: "network" }; }
  if (!r1.ok) {
    log("error", "internal_failed", { ref, status: r1.status, error: r1.error });
    return send(res, 502, { ok: false, message: "We couldn't send your enquiry. Please try again or email us directly." });
  }
  log("info", "internal_sent", { ref, emailId: r1.id });

  const ack = acknowledgementEmail(d, ref);
  let r2;
  try {
    r2 = await sendEmail(apiKey, { from, to: [d.email], reply_to: to.split(",")[0].trim(), subject: ack.subject, html: ack.html, text: ack.text,
      tags: [{ name: "type", value: "enquiry_ack" }] }, `enquiry-${idem}-ack`, fetchImpl);
  } catch (e) { r2 = { ok: false, status: 0, error: "network" }; }
  if (r2.ok) log("info", "ack_sent", { ref, emailId: r2.id });
  else log("error", "ack_failed_ALERT", { ref, status: r2.status, error: r2.error, note: "Enquiry was delivered to the inbox; visitor confirmation failed." });

  return send(res, 200, { ok: true, reference: ref, confirmationSent: r2.ok });
}

module.exports = (req, res) => handler(req, res);
module.exports.handler = handler;
module.exports._hits = hits;
