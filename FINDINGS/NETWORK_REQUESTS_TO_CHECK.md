# NETWORK REQUESTS TO CHECK - QUICK GUIDE

## 🎯 **MOST IMPORTANT REQUESTS FROM YOUR LIST:**

### **1. `/streamrows` - STREAM ROWS DATA** ⭐⭐⭐
```
https://docs.google.com/spreadsheets/u/1/d/1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUw/streamrows?id=...&rpwf=a
```
**THIS IS THE ONE!** This streams all cell data!

**How to check:**
1. Find this request in Network tab
2. Click on it
3. Click **"Response"** tab
4. Press **Ctrl+F** and search: `password`, `F89`, `HWEFLKJ`, `zip`
5. Look at the data - check column count!

### **2. `/bind` - BIND DATA** ⭐⭐
Multiple requests:
```
/bind?id=1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUw&sid=...
```
**How to check:**
- Click each `/bind` request
- Check Response tab
- Look for cell arrays with more than 5 columns

### **3. `/test` - INITIALIZATION** ⭐
```
/test?id=1osKKmlCMDmtANJw8_CQ0dCx_eeE3m4vXy37UsKhWtUw&sid=...
```
**How to check:**
- Click request
- Response tab
- Might show cell structure

---

## 📋 **ACTION ITEMS:**

1. ✅ **Find `/streamrows` request** in Network tab
2. ✅ **Click on it**
3. ✅ **Response tab** → Check JSON data
4. ✅ **Search for:** `F89`, `HWEFLKJ`, `password`, `zip`
5. ✅ **Count columns** in arrays - if 6+, check Column F+

---

## 🔍 **WHAT TO SEARCH IN RESPONSE:**

In Response tab, press Ctrl+F and search:
- `password`
- `pass`
- `F89`
- `HWEFLKJ`
- `hweflkj`
- `zip`
- `open`
- `den`

**If any match found, that might be the password!**

---

**START WITH `/streamrows` REQUEST - THAT HAS ALL CELL DATA!** 🎯

