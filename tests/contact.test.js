"use strict";
const test = require("node:test");
const assert = require("node:assert");
const { handler, _hits } = require("../api/contact");
const { validate, reference } = require("../api/_lib/enquiry");

const good = () => ({
  name: "Asha Rao", email: "asha@example.com", phone: "+91 98765 43210", company: "Rao Foods",
  enquiry_type: "Existing Business", service: "web-mobile-development", budget: "₹1 – 3 Lakh", timeline: "1 – 3 months",
  description: "We need a new website with online ordering for our shop.", submissionId: "abc12345-test-0001", elapsedMs: 9000, _honey: "",
});

function mockReq(body, opts = {}) {
  return { method: opts.method || "POST", headers: Object.assign({ "content-type": "application/json", host: "chamsx.vercel.app", "x-forwarded-for": opts.ip || "10.0.0." + Math.floor(Math.random() * 250) }, opts.headers || {}), body };
}
function mockRes() {
  const r = { statusCode: 0, headers: {}, body: null };
  r.setHeader = (k, v) => { r.headers[k.toLowerCase()] = v; };
  r.end = (s) => { r.body = s ? JSON.parse(s) : null; };
  return r;
}
function mockFetch(plan) {
  const calls = [];
  const fn = async (url, init) => {
    calls.push({ url, headers: init.headers, payload: JSON.parse(init.body) });
    const step = plan[calls.length - 1] || { status: 200, json: { id: "em_" + calls.length } };
    if (step.throw) throw new Error("network down");
    return { ok: step.status >= 200 && step.status < 300, status: step.status, json: async () => step.json };
  };
  fn.calls = calls;
  return fn;
}

test.beforeEach(() => { process.env.RESEND_API_KEY = "re_test_dummy"; process.env.CONTACT_TO = "inbox@example.com"; delete process.env.CONTACT_FROM; _hits.clear(); });

test("valid enquiry sends the internal email, then the acknowledgement", async () => {
  const f = mockFetch([]); const res = mockRes();
  await handler(mockReq(good()), res, { fetch: f });
  assert.strictEqual(res.statusCode, 200);
  assert.strictEqual(res.body.ok, true);
  assert.strictEqual(res.body.confirmationSent, true);
  assert.match(res.body.reference, /^CX-\d{8}-[0-9A-F]{6}$/);
  assert.strictEqual(f.calls.length, 2);
  const [a, b] = f.calls;
  assert.deepStrictEqual(a.payload.to, ["inbox@example.com"]);
  assert.strictEqual(a.payload.reply_to, "asha@example.com");
  assert.strictEqual(a.payload.subject, "New Project Enquiry — Asha Rao");
  assert.ok(a.payload.html.includes(res.body.reference) && a.payload.text.includes("Rao Foods"));
  assert.ok(a.payload.html.includes("Web &amp; Mobile Development"));
  assert.ok(!a.payload.from.includes("asha@example.com"), "visitor must never be the sender");
  assert.deepStrictEqual(b.payload.to, ["asha@example.com"]);
  assert.strictEqual(b.payload.subject, "We've Received Your Enquiry — CHAMSX");
  assert.ok(b.payload.text.includes("Your enquiry reference is " + res.body.reference));
  assert.strictEqual(a.headers.Authorization, "Bearer re_test_dummy");
  assert.strictEqual(a.headers["Idempotency-Key"], "enquiry-abc12345-test-0001-internal");
  assert.strictEqual(b.headers["Idempotency-Key"], "enquiry-abc12345-test-0001-ack");
});

test("a retry of the same submission reuses the reference and idempotency keys", async () => {
  const f1 = mockFetch([]), f2 = mockFetch([]); const r1 = mockRes(), r2 = mockRes();
  await handler(mockReq(good()), r1, { fetch: f1 });
  await handler(mockReq(good()), r2, { fetch: f2 });
  assert.strictEqual(r1.body.reference, r2.body.reference);
  assert.strictEqual(f1.calls[0].headers["Idempotency-Key"], f2.calls[0].headers["Idempotency-Key"]);
});

test("if the internal email fails, the visitor is told it failed and no acknowledgement is sent", async () => {
  const f = mockFetch([{ status: 422, json: { name: "validation_error", message: "bad from" } }]); const res = mockRes();
  await handler(mockReq(good()), res, { fetch: f });
  assert.strictEqual(res.statusCode, 502);
  assert.strictEqual(res.body.ok, false);
  assert.strictEqual(f.calls.length, 1);
});

test("network failure on the internal email is reported as a failure", async () => {
  const f = mockFetch([{ throw: true }]); const res = mockRes();
  await handler(mockReq(good()), res, { fetch: f });
  assert.strictEqual(res.statusCode, 502);
});

test("if only the acknowledgement fails, the enquiry is kept and reported as accepted", async () => {
  const f = mockFetch([{ status: 200, json: { id: "em_1" } }, { status: 403, json: { name: "validation_error" } }]); const res = mockRes();
  const errs = []; const orig = console.error; console.error = (l) => errs.push(l);
  try { await handler(mockReq(good()), res, { fetch: f }); } finally { console.error = orig; }
  assert.strictEqual(res.statusCode, 200);
  assert.strictEqual(res.body.ok, true);
  assert.strictEqual(res.body.confirmationSent, false);
  assert.ok(errs.some((l) => l.includes("ack_failed_ALERT")));
  assert.ok(!errs.join("").includes("asha@example.com"), "logs must not contain personal data");
});

test("invalid input returns field errors and sends nothing", async () => {
  const f = mockFetch([]); const res = mockRes();
  const b = Object.assign(good(), { email: "nope", enquiry_type: "Hacker", description: "short", service: "x" });
  await handler(mockReq(b), res, { fetch: f });
  assert.strictEqual(res.statusCode, 400);
  assert.deepStrictEqual(Object.keys(res.body.fields).sort(), ["description", "email", "enquiry_type", "service"]);
  assert.strictEqual(f.calls.length, 0);
});

test("optional fields may be empty", () => {
  const v = validate(Object.assign(good(), { phone: "", company: "", budget: "", timeline: "" }));
  assert.strictEqual(v.ok, true);
});

test("honeypot and too-fast submissions are dropped silently", async () => {
  for (const extra of [{ _honey: "http://spam" }, { elapsedMs: 400 }]) {
    const f = mockFetch([]); const res = mockRes();
    await handler(mockReq(Object.assign(good(), extra)), res, { fetch: f });
    assert.strictEqual(res.statusCode, 200);
    assert.strictEqual(f.calls.length, 0);
  }
});

test("HTML in input is escaped in the emails, and header injection is flattened", async () => {
  const f = mockFetch([]); const res = mockRes();
  await handler(mockReq(Object.assign(good(), { name: "Eve <script>x</script>\r\nBcc: a@b.c", description: "<img src=x onerror=alert(1)> please build this thing" })), res, { fetch: f });
  const html = f.calls[0].payload.html;
  assert.ok(!html.includes("<script>") && !html.includes("<img src=x"));
  assert.ok(!f.calls[0].payload.subject.includes("\n"));
});

test("rate limit: the sixth enquiry from one IP in ten minutes is refused", async () => {
  let last;
  for (let i = 0; i < 6; i++) { last = mockRes(); await handler(mockReq(good(), { ip: "203.0.113.9" }), last, { fetch: mockFetch([]) }); }
  assert.strictEqual(last.statusCode, 429);
});

test("missing configuration returns 503 instead of pretending to succeed", async () => {
  delete process.env.RESEND_API_KEY; const f = mockFetch([]); const res = mockRes();
  await handler(mockReq(good()), res, { fetch: f });
  assert.strictEqual(res.statusCode, 503);
  assert.strictEqual(f.calls.length, 0);
});

test("only POST with JSON from the site's own origin is accepted", async () => {
  let res = mockRes(); await handler(mockReq(good(), { method: "GET" }), res, { fetch: mockFetch([]) }); assert.strictEqual(res.statusCode, 405);
  res = mockRes(); await handler(mockReq(good(), { headers: { "content-type": "text/plain" } }), res, { fetch: mockFetch([]) }); assert.strictEqual(res.statusCode, 415);
  res = mockRes(); await handler(mockReq(good(), { headers: { origin: "https://evil.example" } }), res, { fetch: mockFetch([]) }); assert.strictEqual(res.statusCode, 403);
  res = mockRes(); await handler(mockReq(good(), { headers: { origin: "https://chamsx.vercel.app" } }), res, { fetch: mockFetch([]) }); assert.strictEqual(res.statusCode, 200);
});

test("reference format is stable for a submission ID", () => {
  const d = new Date("2026-12-16T10:00:00Z");
  assert.strictEqual(reference("abc12345-test-0001", d), reference("abc12345-test-0001", d));
  assert.match(reference("", d), /^CX-20261216-/);
});
