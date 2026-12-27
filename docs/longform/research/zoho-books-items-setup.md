# Research: Zoho Books Items - Goods vs Service, Tax, Selling Price, Inventory Tracking - checked 26 Dec 2026
Video id: zoho-books-items-setup | evergreen daily-lane long video (queue/long)
All pages below opened with WebFetch on 26 Dec 2026 (not snippets). Help = India edition (zoho.com/in/books) unless a row says otherwise.
Real screens (assets/screens, sample INDIA org "Helios"): books/item_new, books/settings_home. India field label "Selling Price" = "Rate" in help.

## Script plan
- Structure: `myth-vs-fact` (8 beliefs, each busted with the help page, the hard one last; switched from rapid-faq because uae-vat-return-zoho-books used rapid-faq on 30 Dec). WHY: Items = many separate small questions
  (goods/service, price, tax, stock, alert, import, clean-up, stock errors); last 4 long rows in structures-used.md are
  myth-vs-fact / comparison-verdict / step-by-step-tutorial / before-after-demo / mistakes-to-avoid, so rapid-faq is free
  (last rapid-faq long: 22 Dec).
- Hook type: question (answer in the first 15 s). Previous long hooks: result-first, mistake.
- Title options: (1) Zoho Books Items: Goods vs Service, Tax, Selling Price and Inventory Tracking (2026) <- chosen (brain's title;
  keyword in first 40 chars, 4 searchable phrases) (2) Zoho Books Items Explained: How to Add Products, Services and Track Stock
  (3) Zoho Books Inventory Tracking: 2 Switches You Must Turn On (Items Setup).
- Thumbnail: chip ZOHO BOOKS | GOODS OR | SERVICE? | + STOCK | pill "2 SWITCHES FOR STOCK".
- Next video in OUTRO: zoho-books-automation (uploaded).

## Doubts this video answers (doubts_bank.yaml added_2026_12_26b + older questions)
1. Goods or Service - which type do I pick? 2. Which price shows on my invoice (Selling Price vs Rate)? 3. Where do I set item tax
(India GST / UAE VAT)? 4. How do I track stock (two switches)? 5. How do I get a low-stock alert? 6. Can I import items from a
spreadsheet? 7. Clone, mark inactive or delete an item? 8. (hard) Tracking switched on late / stock count wrong.

## Fact table
| # | Fact | Value | Source URL | Class |
|---|---|---|---|---|
| F1 | Create an item | Items module (left sidebar) > Items > "+ New" (right side) > enter Type, Name and other details > Save. "Fields in red are mandatory, others are optional." | https://www.zoho.com/in/books/help/items/ | official |
| F2 | Sales Information | Rate = rate at which you sell to customers, appears on sales transactions such as invoices and sales orders; Account = tracks sales of the item; Description | same | official |
| F3 | Purchase Information | Rate = rate you buy at, appears on bills and purchase orders; Account = Cost of Goods Sold account | same | official |
| F4 | Saved details auto-fill | "When you add an item to a customer or vendor transaction, its saved details fill in automatically." (US page wording) | https://www.zoho.com/us/books/help/items/ | official |
| F5 | India default tax | Click Edit icon next to default tax rates, enter the default GST; Intra State Tax Rate and Inter State Tax Rate; can be changed on individual transactions | https://www.zoho.com/in/books/help/items/ | official (India) |
| F6 | UAE item tax | Items > Items > + New > select the tax applicable on the item; auto-populated on future transactions. Standard Rate [5%], Zero Rate [0%], Exempt (select tax-exempt option when creating the transaction), Out of Scope (select when creating transactions) | https://www.zoho.com/ae/books/help/vat-uae/items.html | official (UAE) |
| F7 | Goods vs Service | Real screen shows Type radio: Goods (default selected) / Service, plus Unit. The help pages only say "enter the Type" and do not define Goods / Service or Unit. | assets/screens/books/item_new.png; help pages above | screen = real; definition = NOT in Zoho Books help |
| F8 | Inventory fields | Tick "Track Inventory for this item": Account (tracks the item's inventory, defaults to Inventory Asset), Opening Stock (quantity in hand on opening balance date), Opening Stock rate per unit (cost at which purchased), Reorder Point (notification when stock reaches this level), Preferred Vendor | https://www.zoho.com/in/books/help/items/ | official |
| F9 | Stock moves automatically | Example: opening stock 100; invoice for 70 -> 30; bill for 100 -> 130 | same | official |
| F10 | Org-wide switch | Settings > Preferences > Items > General: check "Enable Inventory Tracking", enter Inventory Start Date, Save. Then Items > + New (or Edit) > check "Track Inventory for this item", fill Inventory Account, Reorder Point, Opening Stock, Opening Stock Rate per Unit > Save. Can track new items and existing ones "for which there are no transactions". | https://www.zoho.com/in/books/kb/items/track-inventory.html | official (KB) |
| F11 | Banner on the real New Item screen | "Enable Inventory to view its stock ... Go to Settings > Preferences > Items and enable inventory." | assets/screens/books/item_new.png | real screen |
| F12 | Reorder alert | Settings > Preferences > Items > General, inventory tracking enabled, tick "Notify me if an item's quantity reaches the reorder point", choose recipient in "Notify to" (lists only addresses under Sender Email Preferences), Save. On reaching the level Zoho Books sends an in-app notification and an email. | https://www.zoho.com/en-ng/books/kb/items/reorder-point-notification.html | official (KB, Nigeria edition URL) |
| F13 | Item Preferences | Out of stock warning (notification when stock falls below zero, Bell icon); Reorder Point notifications; Allow duplicate item names (needs SKU active + mandatory); HSN/SAC (India) | https://www.zoho.com/in/books/help/items/item-preferences.html | official (menu path there says "Settings > Items under General", KB says Preferences > Items: labels differ -> use the path from the real screen banner) |
| F14 | Import items | Items > Items > More icon (top right) > Import Items > Choose File (sample file) > Next > Skip or Overwrite (overwrite needs unique field Item Name, Item ID or SKU, case-sensitive) > encoding / delimiter > Next > Map Fields > Next > Import in Preview. CSV, TSV, XLS; max 1 MB | https://www.zoho.com/in/books/help/items/ | official |
| F15 | Export items | Items > Items > More icon > Export Items; CSV, XLS or XLSX; optional password | https://www.zoho.com/in/books/help/items/other-actions.html | official |
| F16 | Edit | Items > Items > select item > Edit icon. "Any changes you make in the item details will not affect any previous transactions." | other-actions.html | official |
| F17 | Clone | Items > Items > select item > More > Clone Item > adjust on New Item page > Save | other-actions.html | official |
| F18 | Mark inactive / active | More > Mark as Inactive (More > Mark as Active to undo); better option than deleting; inactive items stop appearing in transactions | other-actions.html | official |
| F19 | Delete | Must delete all sales and purchase transactions of the item first (check Reports > Sales by Item and Purchases by Item), then More > Delete > confirm | other-actions.html | official |
| F20 | Bulk update | Items > Items > select items > Bulk Update (fields e.g. Brand, Manufacturer, Purchase Price) | other-actions.html | official (mentioned lightly only) |
| F21 | Inventory Adjustments | Inventory (left sidebar) > Inventory Adjustments > + New; Quantity Adjustment (change stock quantity) or Value Adjustment (change value of existing stock); Reference Number, Date, Reason; Save as Draft (not applied) or Convert to Adjusted (applies, updates stock) | https://www.zoho.com/in/books/help/items/item-adjustments.html | official |
| F22 | My sample sidebar | Items, Sales, Purchases, Time Tracking, Banking, Accountant, Reports, Documents: no "Inventory" entry -> Inventory Adjustments shown as a board | assets/screens/books/item_new.png | real screen |

## Not verified -> not used
- Which Zoho Books plan includes inventory tracking: India pricing page summary and KB conflict / are silent ("six plans listed, does not say which") -> NOT stated. Viewer told to check Zoho's pricing page.
- A definition of Goods vs Service in Zoho Books (only found in Zoho Commerce KB = other product; third-party glossary) -> NOT used as Zoho fact; said "my rule of thumb, Zoho's page does not define it".
- Whether a Service item can track stock -> help silent -> said "check your own screen".
- What happens when tracking is enabled on an item that already has transactions (community snippet said "delete transactions first"; not on an official page opened) -> NOT used; said the page does not say.
- What the Inventory Start Date controls -> KB says nothing -> not explained.
- Unit field meaning -> not on help page -> only pointed at.
- Selling price rounding, MRP, HSN code detail, composite items / Advanced Inventory add-on (needs paid Zoho Inventory) -> out of scope.
- No UAE or other-country screen shown; India GST only spoken from the India help page with the country named.
