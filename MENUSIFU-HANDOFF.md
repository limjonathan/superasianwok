# MenuSifu Handoff

## What this site does

This is a static hybrid restaurant website. It presents the Super Asian Wok
brand, menu preview, food photography, story, location, and hours.

MenuSifu should remain the source of truth for menu availability, modifiers,
ordering, payment, and POS synchronization.

## Configure ordering

When MenuSifu provides the restaurant's ordering URL:

1. Open `app.js`.
2. Replace the empty `MENUSIFU_ORDER_URL` value near the top of the file.
3. Re-upload `app.js` with the rest of the site files.

Until that URL is configured, the site intentionally displays:

> Online ordering coming soon through MenuSifu.

The site does not process orders or payments itself.

## Files to host

Upload these files and directories together, preserving their paths:

- `index.html`
- `style.css`
- `app.js`
- `assets/`

The site uses no PHP, database, server-side runtime, or build step.

## Handoff questions

Before launch, confirm with MenuSifu:

- Whether they can host custom static HTML/CSS/JavaScript files
- Which domain or DNS records should point to their server
- The official restaurant ordering URL
- Whether they require their own template instead of custom files
- Who will manage future menu content and price changes
