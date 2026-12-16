"use strict";
/* Validation, reference IDs and email templates for CHAMSX enquiries.
   Files under api/_lib are not deployed as endpoints by Vercel (leading underscore). */

const crypto = require("crypto");

const ENQUIRY_TYPES = ["Personal Project", "New Business", "Startup", "Existing Business", "Enterprise", "Research / Academic", "Other"];
const SERVICES = {
  "web-mobile-development": "Web & Mobile Development",
  "ai-machine-learning": "AI & Machine Learning",
  "custom-software-saas": "Custom Software & SaaS",
  "automation-integration": "Automation & Integration",
  "cloud-devops": "Cloud & DevOps",
  "data-digital-intelligence": "Data & Digital Intelligence",
  "not-sure": "Not Sure Yet",
};
const BUDGETS = ["Under ₹1 Lakh", "₹1 – 3 Lakh", "₹3 – 7 Lakh", "₹7 – 15 Lakh", "Above ₹15 Lakh", "Not sure yet"];
const TIMELINES = ["As soon as possible", "Within 1 month", "1 – 3 months", "3 – 6 months", "Flexible"];

const EMAIL_RE = /^[^\s@<>()"',;:]+@[^\s@<>()"',;:]+\.[^\s@<>()"',;:]{2,}$/;
const PHONE_RE = /^[+()\d\s-]{7,20}$/;
const ID_RE = /^[A-Za-z0-9-]{8,64}$/;

function clean(v, max) {
  if (typeof v !== "string") return "";
  // strip control characters (keep newlines and tabs), normalise whitespace at the ends
  return v.replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, "").trim().slice(0, max);
}
function oneLine(v) { return v.replace(/[\r\n\t]+/g, " ").replace(/\s{2,}/g, " "); }

/** Returns { ok, data, fields, spam } — fields maps field name to a user-facing error. */
function validate(body) {
  const b = body && typeof body === "object" ? body : {};
  const fields = {};
  const d = {
    name: oneLine(clean(b.name, 100)),
    email: oneLine(clean(b.email, 160)).toLowerCase(),
    phone: oneLine(clean(b.phone, 20)),
    company: oneLine(clean(b.company, 120)),
    enquiryType: oneLine(clean(b.enquiry_type, 40)),
    service: oneLine(clean(b.service, 40)),
    budget: oneLine(clean(b.budget, 40)),
    timeline: oneLine(clean(b.timeline, 40)),
    description: clean(b.description, 4000),
    submissionId: oneLine(clean(b.submissionId, 64)),
  };
  if (d.name.length < 2) fields.name = "Please enter your full name.";
  if (!EMAIL_RE.test(d.email)) fields.email = "Please enter a valid email address.";
  if (d.phone && !PHONE_RE.test(d.phone)) fields.phone = "Please enter a valid phone number.";
  if (!ENQUIRY_TYPES.includes(d.enquiryType)) fields.enquiry_type = "Please choose an enquiry type.";
  if (!Object.prototype.hasOwnProperty.call(SERVICES, d.service)) fields.service = "Please choose a service.";
  if (d.budget && !BUDGETS.includes(d.budget)) fields.budget = "Please choose a budget from the list.";
  if (d.timeline && !TIMELINES.includes(d.timeline)) fields.timeline = "Please choose a timeline from the list.";
  if (d.description.length < 20) fields.description = "Please tell us a little more (at least 20 characters).";
  if (!ID_RE.test(d.submissionId)) d.submissionId = "";

  // Spam signals: honeypot filled, submitted implausibly fast, or link-stuffed descriptions.
  const elapsed = Number(b.elapsedMs);
  const links = (d.description.match(/https?:\/\//gi) || []).length;
  const spam = Boolean(clean(b._honey, 200)) || !(elapsed >= 3000) || links > 5;

  d.serviceLabel = SERVICES[d.service] || "";
  return { ok: Object.keys(fields).length === 0, data: d, fields, spam };
}

/** Deterministic reference from the submission ID, so retries of the same submission keep the same reference. */
function reference(submissionId, now) {
  const seed = submissionId || crypto.randomUUID();
  const h = crypto.createHash("sha256").update(seed).digest("hex").slice(0, 6).toUpperCase();
  const dt = now || new Date();
  const ymd = dt.toISOString().slice(0, 10).replace(/-/g, "");
  return `CX-${ymd}-${h}`;
}

function esc(s) {
  return String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

const FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif";
const MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace";
const SITE_URL = (process.env.SITE_URL || "https://chamsx.vercel.app").replace(/\/+$/, "");
const X_MARK = '<img src="' + SITE_URL + '/assets/brand/chamsx-logo-email.png" width="160" height="36" alt="CHAMSX" style="display:block;border:0;height:36px;width:160px;font:700 20px/1 ' + FONT + ';color:#ffffff">';

function shell(preheader, inner) {
  return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="dark light"><title>CHAMSX</title></head>
<body style="margin:0;padding:0;background:#080A10">
<div style="display:none;max-height:0;overflow:hidden;opacity:0">${esc(preheader)}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#080A10"><tr><td align="center" style="padding:32px 16px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;background:#101521;border:1px solid #273247">
<tr><td style="padding:28px 32px;border-bottom:1px solid #273247">${X_MARK}</td></tr>
${inner}
<tr><td style="padding:22px 32px;border-top:1px solid #273247;font:12px/1.6 ${MONO};color:#6B7588;letter-spacing:1px">BUILD<span style="color:#258BFF">.</span> AUTOMATE<span style="color:#258BFF">.</span> GROW<span style="color:#258BFF">.</span></td></tr>
</table></td></tr></table></body></html>`;
}

function rows(pairs) {
  return pairs.map(([k, v]) => `<tr><td style="padding:10px 0;border-bottom:1px solid #1c2536;font:12px/1.5 ${MONO};color:#6B7588;text-transform:uppercase;letter-spacing:.06em;width:38%;vertical-align:top">${esc(k)}</td><td style="padding:10px 0;border-bottom:1px solid #1c2536;font:15px/1.5 ${FONT};color:#ffffff;vertical-align:top">${esc(v || "—")}</td></tr>`).join("");
}

function internalEmail(d, ref, when) {
  const subject = `New Project Enquiry — ${d.name}`;
  const pairs = [["Reference", ref], ["Submitted", when], ["Full name", d.name], ["Email", d.email], ["Phone", d.phone], ["Company / business", d.company],
    ["Enquiry type", d.enquiryType], ["Service", d.serviceLabel], ["Budget", d.budget], ["Timeline", d.timeline]];
  const html = shell(`${d.enquiryType} enquiry from ${d.name}`, `
<tr><td style="padding:28px 32px 8px;font:300 26px/1.25 ${FONT};color:#ffffff">New project enquiry</td></tr>
<tr><td style="padding:0 32px 18px;font:14px/1.6 ${FONT};color:#A5AFC0">Reply to this email to answer ${esc(d.name)} directly.</td></tr>
<tr><td style="padding:0 32px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0">${rows(pairs)}</table></td></tr>
<tr><td style="padding:22px 32px 6px;font:12px/1.5 ${MONO};color:#6B7588;text-transform:uppercase;letter-spacing:.06em">Project description</td></tr>
<tr><td style="padding:0 32px 28px;font:15px/1.65 ${FONT};color:#ffffff;white-space:pre-wrap">${esc(d.description)}</td></tr>`);
  const text = [`New project enquiry — ${ref}`, `Submitted: ${when}`, "", ...pairs.slice(2).map(([k, v]) => `${k}: ${v || "—"}`), "", "Project description:", d.description, "", "Reply to this email to answer the sender directly."].join("\n");
  return { subject, html, text };
}

function acknowledgementEmail(d, ref) {
  const subject = "We've Received Your Enquiry — CHAMSX";
  const first = d.name.split(" ")[0] || d.name;
  const html = shell(`Your enquiry reference is ${ref}.`, `
<tr><td style="padding:30px 32px 10px;font:300 26px/1.25 ${FONT};color:#ffffff">Hello ${esc(first)},</td></tr>
<tr><td style="padding:0 32px;font:16px/1.7 ${FONT};color:#C9D2E3">
<p style="margin:0 0 14px">Thank you for contacting CHAMSX.</p>
<p style="margin:0 0 14px">We have successfully received your enquiry and appreciate your interest in working with us.</p>
<p style="margin:0 0 14px">Our team will review the information you shared and get back to you.</p></td></tr>
<tr><td style="padding:8px 32px 8px"><table role="presentation" cellpadding="0" cellspacing="0" style="border:1px solid #273247;background:#0B0F18"><tr><td style="padding:14px 18px;font:12px/1.4 ${MONO};color:#6B7588;text-transform:uppercase;letter-spacing:.08em">Your enquiry reference<br><span style="font:600 18px/1.6 ${MONO};color:#258BFF;letter-spacing:.04em">${esc(ref)}</span></td></tr></table></td></tr>
<tr><td style="padding:18px 32px 6px;font:16px/1.7 ${FONT};color:#C9D2E3"><p style="margin:0 0 18px">Thank you for considering CHAMSX as your technology partner.</p>
<p style="margin:0;color:#ffffff">CHAMSX Team</p></td></tr>
<tr><td style="padding:18px 32px 28px;font:13px/1.6 ${FONT};color:#6B7588">You're receiving this because this address was entered on the CHAMSX contact form. If that wasn't you, you can ignore this email.</td></tr>`);
  const text = [`Hello ${first},`, "", "Thank you for contacting CHAMSX.", "",
    "We have successfully received your enquiry and appreciate your interest in working with us.", "",
    "Our team will review the information you shared and get back to you.", "",
    `Your enquiry reference is ${ref}.`, "", "Thank you for considering CHAMSX as your technology partner.", "",
    "BUILD. AUTOMATE. GROW.", "CHAMSX Team"].join("\n");
  return { subject, html, text };
}

module.exports = { validate, reference, internalEmail, acknowledgementEmail, esc, ENQUIRY_TYPES, SERVICES };
