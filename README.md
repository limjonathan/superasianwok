# Super Asian Wok

Ultra-luxury takeaway dining web experience for authentic Malaysian & Thai street kitchen cuisine.

## Features
- Dynamic menu system with instant category filtering
- MenuSifu-ready ordering links with a temporary coming-soon state
- Bespoke culinary photography matching dark obsidian aesthetic
- Fully responsive and accessibility-tuned layout

## MenuSifu handoff

This is a static hybrid restaurant website. The site presents the restaurant
brand, menu preview, photography, story, location, and hours. MenuSifu remains
the source of truth for ordering, availability, modifiers, payment, and POS
synchronization.

When MenuSifu provides the restaurant ordering URL, replace the empty
`MENUSIFU_ORDER_URL` constant near the top of `app.js`. Until then, order
links intentionally display "Online ordering coming soon" and do not submit
orders.
