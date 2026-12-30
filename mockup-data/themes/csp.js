// What a page in the test app may load, as claude.ai lays it down (its page guide, 30 December 2026): nothing fetched, not even data:. Every tool that opens a draft serves it with this, so what's blocked there is blocked here.
// The TVA's pictures were missing on the owner's phone for a day because the tools didn't
module.exports = "default-src 'none'; script-src 'unsafe-inline' blob:; style-src 'unsafe-inline' https://fonts.googleapis.com; font-src data: https://fonts.gstatic.com; img-src data: blob:; media-src data: blob:; worker-src blob:; connect-src 'self'";
