/* Where orders are sent.
 *
 * orderEndpoint: paste the Google Apps Script web app URL here (see docs/ORDERS_SETUP.md).
 *   When set, orders and full-quality photos go to your Google Drive and you get an email.
 * When empty, the site uses Netlify Forms on *.netlify.app (photos are reduced in size),
 * and everywhere else (local preview) it runs in demo mode and sends nothing.
 */
window.HC_CONFIG = {
  orderEndpoint: '',
};
