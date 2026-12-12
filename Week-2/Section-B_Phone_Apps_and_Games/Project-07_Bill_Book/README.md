# Project 7: Bill Book (Section B – Phone Apps and Games)
**Difficulty:** Medium | **Type:** Mobile App / Progressive Web App (PWA) / Android
**BSERC GenAI Internship – Week 2**

---

## 1. Project Overview & Vision
Millions of local neighborhood grocery stores, kirana shops, and independent merchants still record transactions by hand in paper notebooks, rely on desktop calculators, and lose track of daily sales. Connectivity in these locations is often unreliable or intermittent.
**Bill Book** is an offline-first mobile billing application that generates itemized receipts, synthesizes exact-amount dynamic UPI QR codes, shares bills over WhatsApp, and tallies daily revenue without needing internet access.

---

## 2. Core Functional Requirements
1. **Merchant Profile & Inventory Catalog:**
   - Configure shop name, address, GSTIN (optional), and UPI Virtual Payment Address (VPA).
   - Quick-add item catalog with standard pricing (e.g. Rice 1kg - ₹60, Oil 1L - ₹165).
2. **Itemized Billing Engine:**
   - Multi-item line addition with quantity, unit discounts (%), and applicable tax/GST.
   - Real-time subtotal, discount, and grand total computation.
3. **Dynamic UPI QR Code Generator:**
   - Synthesizes a QR code encoding the exact transaction amount adhering to National Payments Corporation of India (NPCI) UPI specs:
     `upi://pay?pa=<UPI_ID>&pn=<SHOP_NAME>&am=<AMOUNT>&cu=INR&tn=Bill_<BILL_NO>`
4. **Instant Receipt Sharing:**
   - Renders a receipt graphic (PNG/PDF) ready for 1-click sharing via WhatsApp Web or mobile share sheet.
5. **Billing Ledger & Daily Sales Summary:**
   - Searchable transaction history with bill numbers (#101, #102...).
   - Daily revenue tally and summary metrics.

---

## 3. Financial Security & Data Integrity Architecture

### 3.1 Strict UPI Deep-Link Validation & Tamper Protection
- **Vulnerability:** Malicious input or formatting glitches in UPI strings can cause payment failures or divert funds.
- **Defensive Implementation:**
  - VPA Regex Validation: `^[a-zA-Z0-9.\-_]{2,256}@[a-zA-Z]{2,64}$`
  - Strict Amount Sanitization: Clamp amounts to positive floats formatted strictly to two decimal places (`am=285.00`).
  - Payee Name Encoding: Use `encodeURIComponent` to prevent parameter injection attacks.

### 3.2 Offline Transactional Integrity (ACID)
- Store ledger records using atomic transactions in local SQLite or IndexedDB.
- Prevent duplicate bill numbers or race conditions during rapid checkouts.

### 3.3 Zero-Cloud Data Privacy
- Financial sales records remain solely on the merchant's hardware.

---

## 4. Verification & "Done When" Checklist
- [ ] **Mathematical Verification:** Total amounts match independent manual calculations across 5 multi-item test bills.
- [ ] **Airplane Mode Operation:** Operates seamlessly in flight mode, and historical bills remain intact across restarts.
- [ ] **Real UPI Scan Verification:** Scanning the generated QR code with any standard UPI app (Google Pay, PhonePe, Paytm) pre-fills the exact bill amount and correct payee name.
- [ ] **Mobile Installation:** Installs and launches reliably on a physical mobile device.

