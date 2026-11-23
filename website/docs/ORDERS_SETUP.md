# Receiving orders with full-quality photos (Google Drive + Gmail)

Out of the box the site works in three modes:

| Where the site runs | What happens to an order |
|---|---|
| `HC_CONFIG.orderEndpoint` is set (recommended) | Order details and **full-quality photos** go to a folder in your Google Drive, and you get an email with a link. Free. |
| On `*.netlify.app` without an endpoint | Netlify Forms. Poster orders arrive with up to 6 reduced-size photos. Photo-print (10×15) orders arrive **without photos**; the customer is asked to send them on Viber. Free plan limits apply. |
| Anywhere else (local preview) | Demo mode. Nothing is sent, and the thank-you page says so. |

## One-time setup (about 5 minutes)

1. Open <https://script.google.com> while signed in to the Gmail account that should receive orders.
2. Click **New project**. Name it `Hristiyana orders`.
3. Delete the sample code and paste the whole content of `website/apps-script/Code.gs`. Click **Save**.
4. Click **Deploy → New deployment**. For type, choose **Web app**.
   - Description: `orders`
   - Execute as: **Me**
   - Who has access: **Anyone**
5. Click **Deploy**, then **Authorize access** and allow it. Google shows a warning because the script is yours and unverified. Choose *Advanced → Go to Hristiyana orders*.
6. Copy the **Web app URL**. It looks like `https://script.google.com/macros/s/AKfy…/exec`.
7. Paste it into `website/src/assets/js/config.js`:

   ```js
   window.HC_CONFIG = {
     orderEndpoint: 'https://script.google.com/macros/s/AKfy…/exec',
   };
   ```

8. Commit and push. Netlify rebuilds the site automatically.

Orders then appear in Google Drive under **Hristiyana Creative – поръчки**, one folder per order (`order.txt` plus the photos). An email arrives for each order.

## Changing the script later

After editing `Code.gs`, use **Deploy → Manage deployments → Edit → Version: New version → Deploy**. The URL stays the same.

## Limits worth knowing

- Google Apps Script with a free Gmail account can send about 100 emails a day. That's plenty for orders.
- Photos are stored in your Google Drive and count towards its free 15 GB. Delete old order folders now and then.
- Photos are resized before upload: posters to at most 3600 px on the long side, 10×15 prints to 2400 px. That's more than enough for A3 and 10×15 prints.
