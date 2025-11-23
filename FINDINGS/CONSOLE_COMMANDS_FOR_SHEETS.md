# CONSOLE COMMANDS FOR GOOGLE SHEETS - Find Hidden Data

## ✅ CORRECTED COMMANDS:

### **1. Search All Text in Page:**
```javascript
// Search all text content for password clues
const allText = document.body.innerText;
if (allText.includes('password') || allText.includes('F89') || 
    allText.includes('HWEFLKJ') || allText.includes('zip')) {
    console.log('FOUND in page text!');
}

// Get all text
console.log(allText);
```

### **2. Search in All Elements:**
```javascript
// Search all elements for password-related text
const allElements = document.querySelectorAll('*');
const found = [];
allElements.forEach(el => {
    const text = el.textContent || el.innerText || '';
    if (text.includes('password') || text.includes('F89') || 
        text.includes('HWEFLKJ') || text.includes('zip') ||
        text.includes('pass') || text.includes('open') || text.includes('den')) {
        found.push({element: el, text: text.substring(0, 100)});
    }
});
console.log('Found elements:', found);
```

### **3. Check for Hidden Elements:**
```javascript
// Find hidden elements with display:none or visibility:hidden
const hidden = [];
document.querySelectorAll('*').forEach(el => {
    const style = window.getComputedStyle(el);
    if (style.display === 'none' || style.visibility === 'hidden' || 
        style.opacity === '0' || el.hasAttribute('aria-hidden')) {
        if (el.textContent && el.textContent.trim().length > 3) {
            hidden.push({
                element: el,
                text: el.textContent.substring(0, 100),
                display: style.display,
                visibility: style.visibility
            });
        }
    }
});
console.log('Hidden elements with text:', hidden);
```

### **4. Search Data Attributes:**
```javascript
// Check data attributes (might contain cell values)
const dataAttrs = [];
document.querySelectorAll('*').forEach(el => {
    Array.from(el.attributes).forEach(attr => {
        if (attr.name.startsWith('data-')) {
            const value = attr.value;
            if (value.includes('password') || value.includes('F89') || 
                value.includes('HWEFLKJ') || value.includes('zip')) {
                dataAttrs.push({element: el, attr: attr.name, value: value});
            }
        }
    });
});
console.log('Data attributes found:', dataAttrs);
```

### **5. Check Google Sheets Specific Elements:**
```javascript
// For Google Sheets, try these selectors
const sheetsCells = document.querySelectorAll('[role="gridcell"]');
console.log('Grid cells found:', sheetsCells.length);
sheetsCells.forEach((cell, i) => {
    if (cell.textContent && (cell.textContent.includes('pass') || 
        cell.textContent.includes('F89') || cell.textContent.includes('zip'))) {
        console.log(`Cell ${i}:`, cell.textContent);
    }
});
```

---

## 🎯 **BETTER METHOD: CHECK NETWORK TAB**

### **Instead of Console, try Network Tab:**

1. **Go to Network Tab** (click "Network" at top)
2. **Clear requests** (trash icon)
3. **Refresh page** (F5)
4. **Filter:** Type `sheets` or `values`
5. **Click on a request** that loads cell data
6. **Check Response tab** - ALL cell data is there!

---

## 💡 **Quick Network Tab Check:**

1. Click **Network** tab
2. Refresh page
3. Look for requests with:
   - `/values` in URL
   - `/batchUpdate` in URL
   - Contains `spreadsheets` in URL
4. Click on it → **Response** tab
5. Search for: `password`, `F89`, `HWEFLKJ`, `zip`

---

## 📋 **All-in-One Search Command:**

```javascript
// Complete search command - paste this in Console:
(function() {
    const keywords = ['password', 'pass', 'F89', 'HWEFLKJ', 'hweflkj', 
                      'zip', 'open', 'den', 'code', 'key'];
    const found = [];
    
    // Search all text
    const bodyText = document.body.innerText || document.body.textContent || '';
    keywords.forEach(kw => {
        if (bodyText.toLowerCase().includes(kw.toLowerCase())) {
            found.push({type: 'body text', keyword: kw});
        }
    });
    
    // Search all elements
    document.querySelectorAll('*').forEach(el => {
        const text = (el.textContent || el.innerText || '').toLowerCase();
        keywords.forEach(kw => {
            if (text.includes(kw.toLowerCase()) && text.trim().length > 0) {
                found.push({
                    type: 'element',
                    keyword: kw,
                    tag: el.tagName,
                    text: (el.textContent || '').substring(0, 100)
                });
            }
        });
        
        // Check attributes
        Array.from(el.attributes).forEach(attr => {
            const value = attr.value.toLowerCase();
            keywords.forEach(kw => {
                if (value.includes(kw.toLowerCase())) {
                    found.push({
                        type: 'attribute',
                        keyword: kw,
                        attr: attr.name,
                        value: attr.value.substring(0, 100)
                    });
                }
            });
        });
    });
    
    console.log('=== SEARCH RESULTS ===');
    console.log('Total matches:', found.length);
    console.table(found);
    return found;
})();
```

---

## ⚠️ **IMPORTANT:**

**Network Tab is MUCH MORE USEFUL** than Console for finding hidden cells!

- ✅ Network Tab shows ALL cell data from API
- ✅ Hidden columns are in API responses
- ✅ Console only shows what's rendered in DOM

**Priority:** Use **Network Tab** instead of Console!

