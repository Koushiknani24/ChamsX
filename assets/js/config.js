/* CHAMSX site settings (public). Use VERIFIED details only. Never put API keys here. */
window.CHAMSX_CONFIG = {
  email: "chamsx.official@gmail.com",       // verified business email (shown on the site)
  whatsappNumber: "",     // verified WhatsApp number with country code, digits only, e.g. 919XXXXXXXXX
  whatsappMessage: "Hello CHAMSX, I would like to discuss a project.",
  // Enquiries are sent to the site's own serverless endpoint (api/contact.js), which emails through Resend.
  // RESEND_API_KEY, CONTACT_TO and CONTACT_FROM are set as Vercel environment variables, never in this file.
  formEndpoint: "/api/contact"
};
