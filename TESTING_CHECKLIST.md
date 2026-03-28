# ✅ Testing & Verification Checklist

## Pre-Launch Setup Verification

### 1️⃣ Environment Setup
- [ ] Python 3.9+ installed (`python --version`)
- [ ] Tesseract OCR installed (`tesseract --version`)
- [ ] Virtual environment created (`venv/` folder exists)
- [ ] Dependencies installed (`pip list | grep flask`)
- [ ] .env file created (if using AI features)

### 2️⃣ Project Structure
- [ ] `backend/app.py` exists
- [ ] `frontend/` folder contains: index.html, style.css, script.js
- [ ] `bankstatement/utils/` has all processing modules
- [ ] `uploads/` folder created
- [ ] `requirements.txt` readable

### 3️⃣ Configuration
- [ ] Tesseract path correct (Windows: C:\Program Files\Tesseract-OCR\)
- [ ] Port 5000 available (not in use)
- [ ] Database connections (if added)
- [ ] CORS settings correct

---

## Startup Testing

### Step 1: Start Backend

**Command:**
```bash
python backend/app.py
```

**✅ Success Indicators:**
- [ ] Terminal shows: "Running on http://127.0.0.1:5000"
- [ ] No error messages
- [ ] No exceptions in console

**🔧 If Failed:**
- [ ] Check Python version: `python --version`
- [ ] Verify Flask installed: `pip install flask`
- [ ] Check port: `netstat -ano | findstr 5000` (Windows)
- [ ] Try port 5001: Change in app.py line 250

### Step 2: Access Frontend

**URL:**
```
http://127.0.0.1:5000
```

**✅ Success Indicators:**
- [ ] Dashboard loads without errors
- [ ] Page title shows "FinFlow"
- [ ] Header visible with logo and buttons
- [ ] "Backend Online" badge shows green
- [ ] All sections load

**🔧 If Failed:**
- [ ] Check browser console (F12 → Console)
- [ ] Verify backend is running
- [ ] Try hard refresh (Ctrl+Shift+R)

---

## Functionality Testing

### Test 1: Backend Health Check

**Via Browser:**
```
http://127.0.0.1:5000/api/health
```

**Expected Response:**
```json
{
  "status": "online",
  "message": "Backend running successfully"
}
```

**✅ Pass:** If you see JSON with status "online"
**❌ Fail:** If page shows error

### Test 2: File Upload - PDF (Digital)

**Steps:**
1. Click "📂 Upload Statement"
2. Select a digital PDF (has extractable text)
3. Click "✨ Analyze"
4. Wait for processing (5-30 seconds)

**✅ Success Indicators:**
- [ ] Upload zone shows filename
- [ ] Loading spinner appears
- [ ] Dashboard updates after processing
- [ ] Summary cards show real data
- [ ] No error messages

**Expected Data:**
- [ ] Income/Expense totals populated
- [ ] Net savings calculated
- [ ] Transaction count shown
- [ ] Date range displayed

### Test 3: File Upload - Scanned PDF

**Steps:**
1. Click "📂 Upload Statement"
2. Select a scanned PDF (image-based)
3. Click "✨ Analyze"
4. Wait for OCR processing (15-60 seconds)

**✅ Success Indicators:**
- [ ] OCR processes file
- [ ] Transactions extracted
- [ ] Data displayed
- [ ] No "OCR failed" error

### Test 4: Image Upload (PNG/JPG)

**Steps:**
1. Upload screenshot of bank statement
2. Click "✨ Analyze"

**✅ Success Indicators:**
- [ ] Image processed successfully
- [ ] Text extracted via OCR
- [ ] Transactions identified
- [ ] Data populated in dashboard

### Test 5: Transaction Display

**After successful upload:**

**✅ Chart:**
- [ ] Doughnut chart appears
- [ ] Categories shown with colors
- [ ] Percentages correct
- [ ] Hoverable tooltips work

**✅ Summary Cards:**
- [ ] Total Income shows positive number
- [ ] Total Expenses shows positive number
- [ ] Net Savings calculated correctly
- [ ] Transaction count accurate

**✅ Transaction Table:**
- [ ] All transactions displayed
- [ ] Date column populated
- [ ] Description shows original text
- [ ] Categories assigned
- [ ] Amounts (debit/credit) correct
- [ ] Balance column calculated

### Test 6: Search Functionality

**Steps:**
1. Type in search box: "amazon"
2. Check results

**✅ Success Indicators:**
- [ ] Only Amazon transactions shown
- [ ] Other rows hidden
- [ ] Search is case-insensitive
- [ ] Works with partial names

**Test More Searches:**
- [ ] Search by date: "2025-03"
- [ ] Search by category: "Food"
- [ ] Search by amount
- [ ] Search by beneficiary

### Test 7: Category Detection

**Verify Categories Are Correct:**
- [ ] Zomato/Swiggy → "Food & Dining"
- [ ] Amazon/Flipkart → "Shopping" 
- [ ] Uber/Metro → "Transport"
- [ ] Netflix/Prime → "Entertainment"
- [ ] Salary → "Salary" (if present)
- [ ] Unknown → "Others"

### Test 8: CSV Export

**Steps:**
1. After analysis, click "⬇️ Download CSV"
2. Save file
3. Open in Excel/Google Sheets

**✅ Success Indicators:**
- [ ] File downloads without errors
- [ ] Filename contains "transactions_"
- [ ] CSV opens in spreadsheet
- [ ] All columns present
- [ ] All data matches dashboard

**Verify Columns:**
- [ ] Date
- [ ] Description
- [ ] Category
- [ ] Withdrawals
- [ ] Deposits
- [ ] Balance

### Test 9: Error Handling

**Test Various Error Scenarios:**

**Invalid File Format:**
```
Upload .txt file → Should show error
Expected: "File type not allowed"
```

**Empty File:**
```
Upload empty PDF → Should show error
Expected: "No text extracted"
```

**Non-Bank Statement:**
```
Upload random PDF → Should show error
Expected: "Text doesn't appear to be a bank statement"
```

**Corrupted File:**
```
Upload corrupted PDF → Should show error
Expected: "File processing failed"
```

### Test 10: Multiple Uploads

**Verify app handles multiple uploads:**

**Steps:**
1. Upload file 1 → Process
2. Upload file 2 → Process
3. Upload file 3 → Process

**✅ Success Indicators:**
- [ ] Each upload processes independently
- [ ] Data refreshes correctly
- [ ] No memory leaks
- [ ] Previous data replaced
- [ ] Files saved with timestamps in uploads/

---

## Performance Testing

### Response Time

| Action | Target | Acceptable |
|--------|--------|-----------|
| Dashboard load | <2s | <5s |
| File upload | <1s | <5s |
| PDF processing | 5-30s | <60s |
| Chart render | <1s | <3s |
| Table display | <2s | <5s |
| Search filter | <100ms | <500ms |
| CSV download | <1s | <5s |

**Testing:**
- [ ] Access dashboard (measure load time)
- [ ] Upload small file (record processing time)
- [ ] Upload large file (record processing time)
- [ ] Search various terms (measure response)

### Memory Usage

**Check Task Manager/Activity Monitor:**
- [ ] Python process steady (<500MB for normal use)
- [ ] No continuous growth
- [ ] Browser memory stable

---

## Browser Compatibility Testing

**Test on Multiple Browsers:**

| Browser | Windows | Mac | Linux |
|---------|---------|-----|-------|
| Chrome | [ ] | [ ] | [ ] |
| Firefox | [ ] | [ ] | [ ] |
| Safari | - | [ ] | - |
| Edge | [ ] | [ ] | - |

**For Each Browser Test:**
- [ ] Dashboard loads
- [ ] File upload works
- [ ] Charts render
- [ ] Tables display
- [ ] Search works
- [ ] CSV export works

---

## Data Accuracy Testing

### Mathematical Verification

**Sample Data:**
```
Transaction 1: Income 100,000
Transaction 2: Expense 30,000
Transaction 3: Expense 20,000
Expected Total Income: 100,000
Expected Total Expense: 50,000
Expected Net Savings: 50,000
```

**Testing:**
1. Create test statement with above data
2. Upload and process
3. Verify calculations match

**✅ Pass If:**
- [ ] Total Income = 100,000
- [ ] Total Expense = 50,000
- [ ] Net Savings = 50,000
- [ ] Savings Rate = 50%

### Category Accuracy

**Create test file with:**
- [ ] Zomato transaction → Should categorize as "Food & Dining"
- [ ] Amazon transaction → Should categorize as "Shopping"
- [ ] Uber transaction → Should categorize as "Transport"
- [ ] Netflix transaction → Should categorize as "Entertainment"
- [ ] Unknown text → Should categorize as "Others"

---

## Storage Verification

### Check Upload Directory

**Command:**
```bash
ls -la uploads/  # Mac/Linux
dir uploads/     # Windows
```

**✅ Should See:**
- [ ] Files named `statement_YYYYMMDD_HHMMSS_*.pdf/jpg/png`
- [ ] Multiple timestamped files from tests
- [ ] Files accessible and readable

### Database (if implemented)

- [ ] Data persists between sessions
- [ ] Transactions stored correctly
- [ ] History accessible
- [ ] No data loss

---

## Security Verification

### File Validation

**Test Invalid Files:**
- [ ] .exe file upload → Rejected ✓
- [ ] .txt file upload → Rejected ✓
- [ ] .doc file upload → Rejected ✓
- [ ] Only .pdf/.jpg/.png → Allowed ✓

### Filename Sanitization

**Test Malicious Filenames:**
- [ ] `../../etc/passwd` → Sanitized ✓
- [ ] Filename with special chars → Handled ✓
- [ ] Very long filename → Truncated ✓

### CORS & Headers

**Check Browser Console (F12):**
- [ ] No "CORS error" messages
- [ ] Requests have correct headers
- [ ] Cross-origin requests allowed

---

## Accessibility Testing

### Keyboard Navigation

- [ ] Can tab through all interactive elements
- [ ] Enter key works on buttons
- [ ] Search box is keyboard accessible

### Color Contrast

- [ ] Text readable on dark background
- [ ] Sufficient contrast ratio (WCAG AA)
- [ ] Not reliant on color alone

### Screen Reader (Optional)

- [ ] Semantic HTML structure
- [ ] Labels on all inputs
- [ ] Descriptions for visual elements

---

## Final Checklist

**Before Marking "Ready for Production":**

### Functionality
- [ ] All endpoints responding
- [ ] File upload working
- [ ] Data processing accurate
- [ ] UI rendering correctly
- [ ] Export functions working

### Reliability
- [ ] Error handling comprehensive
- [ ] No console errors
- [ ] Graceful failure modes
- [ ] Data persistence confirmed

### Performance
- [ ] Load times acceptable
- [ ] Memory usage stable
- [ ] Processing speed adequate
- [ ] No performance regressions

### Security
- [ ] File validation working
- [ ] Input sanitization applied
- [ ] CORS properly configured
- [ ] No sensitive data exposed

### Documentation
- [ ] README complete
- [ ] Setup guide clear
- [ ] API documented
- [ ] Troubleshooting included

---

## Sign-Off

| Item | Status | Date | Notes |
|------|--------|------|-------|
| Setup Verification | [ ] | | |
| Startup Testing | [ ] | | |
| Functionality Testing | [ ] | | |
| Performance Testing | [ ] | | |
| Compatibility Testing | [ ] | | |
| Security Testing | [ ] | | |
| Documentation Review | [ ] | | |
| Final Approval | [ ] | | |

---

## Test Summary Report

```
Date: ___________
Tester: ___________
Environment: Windows / Mac / Linux
Python Version: ___________
Browser: ___________

Total Tests: ___
Passed: ___
Failed: ___
Skipped: ___

Overall Status: ☐ PASS  ☐ FAIL  ☐ PARTIAL

Notes:
_______________________________________________________________
_______________________________________________________________

Recommendations:
_______________________________________________________________
_______________________________________________________________
```

---

## Next Steps After Testing

1. **If All Tests Pass:**
   - [ ] Mark as "Production Ready"
   - [ ] Back up configuration
   - [ ] Document any customizations
   - [ ] Train users if needed

2. **If Tests Fail:**
   - [ ] Document failures
   - [ ] Prioritize fixes
   - [ ] Retest after fixes
   - [ ] Repeat testing cycle

3. **Ongoing Monitoring:**
   - [ ] Monitor error logs
   - [ ] Track performance metrics
   - [ ] Collect user feedback
   - [ ] Plan improvements

---

**Good luck with your testing! ✅**

For issues encountered, see README.md troubleshooting or run:
```bash
python backend/app.py  # Check for detailed error messages
```
