# 🌍 Ubuntu Image Fetcher

> "I am because we are." — Ubuntu Philosophy  

This project demonstrates the Ubuntu spirit of **community, sharing, and respect** while teaching Python skills like **file handling**, **HTTP requests**, and **error management**.  

The program allows you to **fetch images from the web**, store them in a local directory, and handle errors gracefully — strengthening digital connections just like Ubuntu strengthens human connections.  

---

## ✨ Features

- ✅ Fetches images from any valid URL using the `requests` library  
- ✅ Saves images to a **Fetched_Images/** folder (created automatically)  
- ✅ Extracts filenames from URLs or generates unique names if missing  
- ✅ Checks HTTP headers to ensure only images are saved  
- ✅ Skips **duplicate downloads** (no wasted space)  
- ✅ Handles multiple URLs at once (comma separated input)  
- ✅ Gracefully manages errors like bad URLs or failed connections  

---

### 🛠️ Installation

Clone the repository and install the requirements:

```bash
git clone https://github.com/Mut1s0/Ubuntu_Requests.git
cd Ubuntu_Requests
pip install requests

---


#### Run the Program

python ubuntu_fetcher.py