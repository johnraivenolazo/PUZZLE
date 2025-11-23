# DEVTOOLS QUICK GUIDE - Ano i-check

## 🎯 PRIORITY 1: NETWORK TAB (MOST IMPORTANT!)

### **Steps:**
1. **Click "Network" tab** (top bar, next to Sources)
2. **Clear** existing requests (trash icon)
3. **Refresh page** (F5)
4. **Filter:** Type `sheets` or `values` in filter box
5. **Click on a request** that shows spreadsheet data
6. **Go to "Response" tab**
7. **Look for:** Cell data, columns beyond E, password text

### **What to Look For:**
- Requests containing `/values` or `/batchUpdate`
- JSON responses with cell arrays
- Check if there are **more than 5 columns** in responses
- Look for Column F, G, H, I, J, etc.
- Search response for: `password`, `F89`, `HWEFLKJ`, `zip`

---

## 🎯 PRIORITY 2: CONSOLE TAB

### **Steps:**
1. **Click "Console" tab**
2. **Type this and press Enter:**

```javascript
// Get all cells
document.querySelectorAll('td').forEach(cell => {
    if (cell.textContent.includes('pass') || 
        cell.textContent.includes('F89') || 
        cell.textContent.includes('HWEFLKJ')) {
        console.log('FOUND:', cell.textContent);
    }
});
```

3. **Check output** for any matches

---

## 🎯 PRIORITY 3: ELEMENTS TAB

### **Steps:**
1. **Click "Elements" tab**
2. **Press Ctrl+F** (Find)
3. **Search for:**
   - `password`
   - `F89`
   - `HWEFLKJ`
   - `hweflkj`
   - `zip`
   - `open`
   - `den`

4. **Check results** - might find hidden text!

---

## 📋 SUMMARY:

**Most Important:** ✅ **Network Tab** → Check Response of requests with `/values`  
**Backup:** ✅ **Console Tab** → Run JavaScript commands  
**Last:** ✅ **Elements Tab** → Search HTML

**Focus on Network Tab - that's where hidden data usually is!**

