# NETWORK TAB - STEP BY STEP GUIDE

## 🎯 **STEP-BY-STEP: How to Find Hidden Cells in Network Tab**

### **STEP 1: Go to Network Tab**
1. In Chrome DevTools, click **"Network"** tab (top bar)
2. Make sure it's **recording** (red circle should be ON)

### **STEP 2: Clear and Refresh**
1. Click **trash icon** (clear all requests)
2. Press **F5** or **Ctrl+R** to refresh the spreadsheet
3. This will capture all new requests

### **STEP 3: Filter Requests**
1. In the **filter box** (top of Network tab), type: `sheets`
2. Or type: `values` (this finds requests that get cell data)
3. You'll see filtered requests

### **STEP 4: Find Cell Data Request**
Look for requests with:
- URL containing `/values` 
- URL containing `/batchUpdate`
- URL containing your spreadsheet ID: `1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUw`
- Type: `xhr` or `fetch`

**Example URLs to look for:**
- `...spreadsheets/d/1osKKm.../values/...`
- `...batchUpdate?...`
- Anything with `sheets` or `values` in URL

### **STEP 5: Click on Request**
1. **Click on the request** (usually one of the filtered ones)
2. It will show details in tabs below

### **STEP 6: Check Response Tab**
1. Click **"Response"** tab
2. You'll see JSON data with cell values
3. Look for arrays like:
   ```json
   {
     "values": [
       ["Name", "Date", "Location", "Notes", "Reference", "HIDDEN COLUMN"],
       ["John", "2024-03-01", "Bearden", "No trace", "A3F4...", "PASSWORD HERE"]
     ]
   }
   ```

### **STEP 7: Search for Password**
1. Press **Ctrl+F** (Find in response)
2. Search for:
   - `password`
   - `F89`
   - `HWEFLKJ`
   - `hweflkj`
   - `zip`
   - `pass`
   - `open`
   - `den`

### **STEP 8: Check All Columns**
- Look at the arrays - count the columns
- If you see **more than 5 columns**, check those!
- Hidden columns are usually after Column E

---

## 💡 **WHAT TO LOOK FOR:**

### **In Response JSON:**
```json
{
  "values": [
    ["Header1", "Header2", "Header3", "Header4", "Header5", "HiddenHeader"],
    ["Value1", "Value2", "Value3", "Value4", "Value5", "PASSWORD"]
  ]
}
```

- **`values`** array contains all rows
- Each row is an array with cell values
- If array has **6 or more elements**, Column F+ might have password!

### **Example:**
If you see:
```json
["John", "2024-03-01", "Bearden", "No trace", "A3F4...", "hweflkj"]
                                                                  ↑
                                                         This might be password!
```

---

## 🔍 **QUICK TIPS:**

1. **Look for longest arrays** - more columns = more data
2. **Check all sheets** - there might be requests for each sheet tab
3. **Scroll down** in Response - password might be in later rows
4. **Search multiple times** - try different keywords

---

## ⚠️ **IF YOU DON'T SEE /values REQUEST:**

1. **Try scrolling** in the spreadsheet (this triggers new requests)
2. **Change sheet tab** (this loads new data)
3. **Wait a few seconds** - requests load after page loads
4. **Check other request types** - might be under different filter

---

## 📋 **SUMMARY:**

**Best Method:**
1. ✅ Network Tab
2. ✅ Filter: `sheets` or `values`
3. ✅ Click request with `/values` in URL
4. ✅ Response tab → Check JSON
5. ✅ Look for arrays with 6+ columns
6. ✅ Search for password keywords

**This will find hidden cells even if they're not visible in browser!**

