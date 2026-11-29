# Zoho Books bill approval (evergreen how-to) - research 2026-11-29
No news topic passed the 2-source rule today (searched Zoho news, UAE FTA, ZATCA: newest items Oct 2026, already covered). Evergreen how-to, sources = Zoho help pages (checked 29 Nov 2026).

| fact | value | source | official |
|---|---|---|---|
| Old flow path | Settings (top right) > Organization > Approvals > Purchase Approval tab > Enable Purchase Approval | https://www.zoho.com/books/kb/transaction-approval/enable-purchase-transaction-approval.html | Zoho |
| Covered modules (purchase) | Purchase orders, bills, vendor credits | same | Zoho |
| Default after enabling | "All the approvers can approve" (all active admins); can be changed | same | Zoho |
| Three preferences (old flow) | Don't configure Purchase Approval / All the approvers can approve / Configure multi-level approval with specific approvers | same + https://www.zoho.com/books/help/transaction-approval/enable-transaction-approval.html | Zoho |
| Multi-level | up to 10 levels / approvers; add with "+ Add New Level"; click Save | enable-transaction-approval.html | Zoho |
| Show Approvers | link next to "All the approvers can approve" shows who the approvers are | enable-transaction-approval.html | Zoho |
| Disable | choose Don't configure Purchase Approval, Save | enable-transaction-approval.html | Zoho |
| New per-module flow | Settings > Bills module > Approvals tab; types No Approval / Simple (any admin or approver) / Multi-Level (up to 10 levels) / Custom (criteria-based); configure approvers, Approval Preferences, Notification Preferences; Save. Simple: "further actions can be performed only after the transaction is approved" | https://www.zoho.com/en-fr/books/kb/transaction-approval/enable-approval-for-a-module.html | Zoho |
| Statuses | Draft, Pending Approval, Approved, Rejected | https://www.zoho.com/ae/books/help/transaction-approval/transaction-approval-workflow.html | Zoho |
| Submit | anyone in org can submit; "Save and Submit" on a new one, or "Submit for Approval" on Details page; only Draft can be submitted | workflow page | Zoho |
| Approve | Details page "Approve", or bulk from list; user needs approve permission for the module | workflow page | Zoho |
| Final Approve | multi-level only; admins who are not current approvers: More > Final Approve (bypasses hierarchy) | workflow page | Zoho |
| Reject | admins/approvers; enter a reason, click Reject; in multi-level, any one rejection rejects it even if earlier approvers approved | workflow page | Zoho |
| Send back | convert to draft by entering a reason, without rejecting | workflow page | Zoho |
| Resubmit | open rejected transaction > Resubmit > Yes | workflow page | Zoho |
| Notifications | only if enabled in module Notification Preferences; approvers get in-app + email, submitter notified on approve/reject | workflow page | Zoho |
| Screen (assets) | books/bill_approval_settings: Purchase Approval tab, Enable Purchase Approval button, tabs Sales/Purchase/Inventory, "Migrate Now" banner for the new per-module flow | assets/screens/index.yaml | own screenshot |

Not verified -> not used: whether a bill can be paid before approval (pages silent; do not claim, except Simple Approval line quoted above), self-approval, edit after approval, value limits, any plan/price info, any Zoho Books UAE/KSA specifics.
Other screens usable: books/bills_list, books/bill_new (Save as Draft / Save as Open buttons), books/bill_custom_fields (Approver custom field idea - label as an idea, not a Zoho feature).
Real channel videos to point to: zoho-books-credit-notes (27 Nov), zoho-books-automation (21 Nov).

## Script plan
- Structure: comparison-verdict (approval types: Simple vs Multi-Level vs Custom, verdict per team type). WHY: the fact table is a choice between approval types plus a setup; last 4 longs were before-after-demo, timeline-update, rapid-faq, mistakes-to-avoid.
- Hook type: question ("Who checks a vendor bill before your team pays it?"); last long used mistake. Loop opened: the Final Approve bypass, closed in chapter 3.
- Title options: (1) Zoho Books Bill Approval: Simple vs Multi-Level Setup [chosen] (2) Zoho Books Purchase Approval: Set It Up Step by Step (3) Approve Vendor Bills in Zoho Books: 4 Types Compared
- Thumbnail: BILL / APPROVAL / SET UP, pill "SIMPLE vs MULTI".
- Not claimed: bill payment blocked before approval (only the quoted Simple line), self-approval, limits, plans. Approver custom field labelled as channel idea.
