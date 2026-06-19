# Odoo14 Library Module

Custom Odoo 14 addon for a simple library management system.

## Included Addon

- `addons/library`

## Features

- Librarian and student security groups
- Book, student, loan slip, and review management
- Student book checkout, return, and lost-book flows
- Student report menu with Total Cost Summary preview
- Lost-books total cost report
- Book review summary action from the Book action menu

## Install

1. Copy this repository's `addons/library` folder into your Odoo 14 addons path, or include this repository's `addons` folder in `addons_path`.
2. Restart Odoo.
3. Install the `Library` module from Apps.

Example update command:

```bash
python ./odoo-bin -c odoo.conf -d odoo14 -u library --stop-after-init
```

Then start Odoo normally:

```bash
python ./odoo-bin -c odoo.conf
```

## Notes

PDF report generation requires `wkhtmltopdf`. The Total Cost Summary report opens in preview first; use the preview Print button to save or print from the browser.
