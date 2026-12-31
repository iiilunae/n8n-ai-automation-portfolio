# Multi-Platform Shorts Automation System

## 💡 Project Concept & Vision

### **The Problem**
Content creators, digital marketers, and media agencies waste hours manually re-uploading the same short-form video (Shorts, Reels, TikToks) across multiple social platforms. Each platform requires logging in, attaching media, writing captions, configuring tags, and clicking publish. This process is repetitive, error-prone, and unsustainable for high-volume publishing.

### **The Solution**
The **Multi-Platform Shorts Automation System** is an intelligent, autonomous pipeline built using **n8n**. It turns a multi-step manual publishing workflow into a **"Single-Upload Engine"**. A creator simply drops a single `.mp4` file into a monitored Google Drive folder. The system then automatically fetches metadata, generates direct media streams, formats captions according to platform standards, and concurrently publishes the video across:
1. **YouTube Shorts**
2. **Instagram Reels**
3. **Facebook Reels**
4. **TikTok**

### **Core Business Value**
* **Time Savings:** Reduces posting time per video from ~20 minutes down to ~5 seconds (file drop).
* **Maximum Reach:** Ensures 100% cross-platform coverage for every piece of content created.
* **Zero Cost Infrastructure:** Built using free-tier developer APIs (Google Cloud, Meta Developers, TikTok Developers, OpenRouter).
* **Reliability:** Built-in error catching and automated logging eliminate human mistakes.

---

## 🏗️ System Architecture & Workflow Logic

```
   +-----------------------+
   |   Google Drive        |
   |   (Pending_Shorts)    |
   +-----------+-----------+
               |
               v
   +-----------------------+
   |   n8n Trigger Node    |
   +-----------+-----------+
               |
               v
   +-----------------------+
   |  Fetch Metadata       | <---> Google Sheets (Metadata DB)
   +-----------+-----------+
               |
   +-----------+-----------------------+-----------------------+
   |           |                       |                       |
   v           v                       v                       v
+------+   +-------+               +-------+               +-------+
|  YT  |   |  IG   |               |  FB   |               |TikTok |
|Node  |   | Request|              | Request|              | Request|
+---+--+   +---+---+               +---+---+               +---+---+
    |          |                       |                       |
    +----------+-----------+-----------+-----------------------+
                           |
                           v
              +-------------------------+
              | Update Log & Cleanup    | ---> Google Sheets (Status: Published)
              +-------------------------+ ---> Move File to `Published_Shorts`

```

### **Detailed Step-by-Step Execution Flow:**

1. **Trigger Phase:** n8n monitors a dedicated Google Drive folder (`Pending_Shorts`) for new video files (`.mp4`).

2. **Metadata Processing Phase:** n8n retrieves matching metadata (Title, Description, Tags) from a connected **Google Sheet**.

3. **Link Conversion Phase:** Generates a direct, public download URL for the video file required by social platform APIs.

4. **Parallel Execution Phase:**

   * **YouTube Shorts:** Uses the native YouTube Data API v3 node to upload video with `#Shorts` appended.

   * **Instagram Reels:** Executes a 2-step HTTP Request via Meta Graph API (Create Media Container -> Publish Container).

   * **Facebook Reels:** Executes an HTTP Request targeting the Facebook Page Video API.

   * **TikTok:** Executes a Direct Post HTTP API request using an OAuth2 Refresh Token flow.

5. **Logging & Cleanup Phase:**

   * Updates the status in Google Sheets to `Published` alongside published post links.

   * Moves the original video file from `Pending_Shorts` to `Published_Shorts` in Google Drive.

6. **Error Notification:** An `Error Trigger` node catches any failure and dispatches instant alerts via Telegram/Email.

---

## 🔑 Required APIs & Credentials Overview

| Platform | API Name | Key Credentials Required | Cost / Quota Limits |
| ----- | ----- | ----- | ----- |
| **YouTube** | YouTube Data API v3 | Client ID, Client Secret | Free (~10,000 units/day; ~6 uploads/day) |
| **Instagram** | Instagram Graph API | App ID, App Secret, Long-Lived Token | Free (Rate limited per account) |
| **Facebook** | Page Video API | App ID, App Secret, Page Access Token | Free |
| **TikTok** | Direct Post API | Client Key, Client Secret, Refresh Token | Free (`video.upload` scope required) |
| **OpenRouter / AI** | OpenRouter API | API Key (`:free` models) | Free (For AI title/description generation) |

---

## 🛠️ Required Setup & Tools

1. **Automation Engine:** n8n (Self-Hosted Docker instance or n8n Cloud).
2. **Storage & Database:** Google Drive & Google Sheets.
3. **Developer Accounts:**
   * [Google Cloud Console](https://console.cloud.google.com/)
   * [Meta for Developers](https://developers.facebook.com/)
   * [TikTok Developer Portal](https://developers.tiktok.com/)
   * [OpenRouter](https://openrouter.ai/) *(Optional for AI content enrichment)*

---

## 📅 6-Week Implementation Timeline

### **Week 1: Infrastructure Setup & Platform API Access**
* Deploy n8n environment and configure Google Drive folders/Google Sheet tracking.
* Set up Google Cloud Console project and enable **YouTube Data API v3**.
* Register a Business App on **Meta for Developers** and configure Instagram/Facebook access.
* Register on **TikTok Developer Portal** and apply for `Direct Post API`.

### **Week 2: Core Trigger Pipeline & File Handling**
* Build Google Drive trigger node in n8n for `Pending_Shorts`.
* Create direct `.mp4` file URL generator logic.
* Connect Google Sheets node to fetch titles, descriptions, and hashtags.

### **Week 3: YouTube Shorts Automation**
* Authenticate YouTube OAuth credentials inside n8n.
* Build upload pipeline with title, description, and `#Shorts` tags.
* Run end-to-end upload tests and verify quota consumption.

### **Week 4: Meta Automation (Instagram & Facebook Reels)**
* Implement 2-step Instagram Reels container & publish HTTP Requests.
* Build Facebook Page Video API HTTP Request node.
* Construct an automated monthly token-refresh sub-workflow.

### **Week 5: TikTok Direct Post & Error Resilience**
* Set up TikTok Direct Post HTTP node with OAuth2 Refresh Token management.
* Parallelize all 4 platform nodes.
* Add an `Error Trigger` notification node for real-time failure alerts.

### **Week 6: Testing, Archiving & Final Deployment**
* Implement logging back to Google Sheets (`Published` status + post URLs).
* Add automated file movement from `Pending_Shorts` to `Published_Shorts`.
* Run multi-video stress tests and activate workflow in Production mode.