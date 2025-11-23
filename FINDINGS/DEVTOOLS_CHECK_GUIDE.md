# DEVTOOLS CHECK GUIDE - Find Hidden Cells/Password

## 🔍 WHAT TO CHECK IN CHROME DEVTOOLS

### **CURRENT VIEW: Sources Panel**
You're in the **Sources** panel - this shows files, but we need to check **Network** and **Console** for data!

---

## ✅ STEP 1: GO TO NETWORK TAB (MOST IMPORTANT!)

### **Steps:**
1. Click **"Network"** tab (top bar)
2. **Refresh the page** (F5 or Ctrl+R)
3. Look for requests to Google Sheets API

### **What to Look For:**
- Requests containing `/values` or `/batchUpdate`
- Requests with spreadsheet data
- Check **Response** tab for each request
- Hidden cells might be in API responses!

### **Filter:**
- Type `sheets` in filter box
- Or type `values` to find data requests
- Look for requests that return cell data

---

## ✅ STEP 2: CHECK CONSOLE TAB

### **Steps:**
1. Click **"Console"** tab
2. Type this command and press Enter:

```javascript
// Get all cell values
google.script.host.editor.getActiveSheet().getDataRange().getValues()
```

Or try:
```javascript
// Check for hidden columns
console.log(document.querySelectorAll('[aria-hidden="true"]'))
```

### **What to Look For:**
- Any data printed in console
- Error messages that might reveal data
- Hidden elements in DOM

---

## ✅ STEP 3: CHECK APPLICATION/STORAGE TAB

### **Steps:**
1. Click **"Application"** tab
2. Check **Local Storage** and **Session Storage**
3. Look for spreadsheet data stored in browser

### **What to Look For:**
- Keys containing "sheet", "cell", "value"
- Data that might include hidden cells
- Cached spreadsheet data

---

## ✅ STEP 4: CHECK ELEMENTS TAB

### **Steps:**
1. Click **"Elements"** tab
2. Press **Ctrl+F** (Find)
3. Search for:
   - `password`
   - `pass`
   - `F89`
   - `HWEFLKJ`
   - `hweflkj`
   - `zip`
   - `open`
   - `den`

### **What to Look For:**
- Hidden elements with `display: none` or `visibility: hidden`
- Elements with `aria-hidden="true"`
- Text content that might be hidden

---

## 🎯 BEST METHOD: NETWORK TAB

### **Detailed Steps:**

1. **Go to Network Tab:**
   - Click "Network" tab at top
   - Make sure it's recording (red circle should be on)

2. **Refresh Page:**
   - Press F5 or Ctrl+R
   - This will capture all network requests

3. **Filter Requests:**
   - In filter box, type: `sheets` or `values`
   - This shows Google Sheets API requests

4. **Check Each Request:**
   - Click on a request
   - Go to **"Response"** tab
   - Look for cell data
   - Hidden columns might be in response!

5. **Look for:**
   - Requests ending in `/values`
   - Requests with `batchUpdate`
   - JSON responses containing cell arrays
   - Check if there are columns beyond E!

---

## 📋 SPECIFIC THINGS TO CHECK:

### **In Network Tab:**
- ✅ Requests to `/spreadsheets/d/1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUw/values`
- ✅ Check Response tab - look for arrays with more than 5 columns
- ✅ Look for Column F, G, H, I, J, etc. in responses
- ✅ Search response for: `password`, `pass`, `F89`, `HWEFLKJ`, `zip`

### **In Console Tab:**
- ✅ Type: `document.querySelectorAll('td')` - get all cells
- ✅ Check for hidden elements
- ✅ Try to access sheet data via JavaScript

### **In Elements Tab:**
- ✅ Search HTML for password-related text
- ✅ Check for hidden divs/spans
- ✅ Look for data attributes

---

## 💡 QUICK CHECK COMMANDS:

### **In Console Tab, try these:**

```javascript
// Get all visible cells
document.querySelectorAll('td').forEach(cell => {
    if (cell.textContent.includes('pass') || 
        cell.textContent.includes('F89') || 
        cell.textContent.includes('HWEFLKJ')) {
        console.log('FOUND:', cell.textContent);
    }
});

// Check for hidden columns
document.querySelectorAll('[aria-hidden="true"]').forEach(el => {
    console.log('HIDDEN:', el.textContent);
});

// Try to access sheet data
if (window.google && window.google.script) {
    console.log('Google Sheets API available');
}
```

---

## 🔍 WHAT YOU'RE LOOKING FOR:

1. **Password text** in any response/data
2. **Column F, G, H, I, J, etc.** in API responses
3. **Hidden elements** with password-like text
4. **Cell values** beyond Column E
5. **Any text** containing: `F89`, `HWEFLKJ`, `hweflkj`, `zip`, `password`, `pass`

---

## ⚠️ IMPORTANT:

- **Network tab** is the BEST place to find hidden data
- API responses often contain ALL cell data (even hidden)
- Check Response tab of each request
- Look for JSON arrays with cell values
- Hidden columns might be in the response even if not visible!

---

## 📝 SUMMARY:

**Priority 1:** ✅ **Network Tab** - Check API responses for cell data  
**Priority 2:** ✅ **Console Tab** - Try JavaScript commands  
**Priority 3:** ✅ **Elements Tab** - Search HTML for hidden text  
**Priority 4:** ✅ **Application Tab** - Check stored data

**Most Important:** Check **Network Tab → Response** of requests containing `/values` or `sheets`!

---

**Created:** 2024  
**Purpose:** Guide for checking DevTools to find hidden cells/password

