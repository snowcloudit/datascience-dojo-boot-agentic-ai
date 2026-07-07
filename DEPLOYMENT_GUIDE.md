# Deployment Guide

This guide walks you through deploying your LLM project on
**Streamlit Cloud**. You will:

1. Create a **GitHub repository**
2. Upload your project files
3. Deploy on **Streamlit Cloud**

Follow the steps carefully for a smooth deployment. If you encounter any
issues, reach out on **Discord** for support.

---

## Step 1: Creating a GitHub Repository

### 1.1 Navigate to GitHub

1. Go to your [GitHub account](https://github.com/).
2. Make sure you're logged in.
3. Click the **"+"** button in the top right corner.

![GitHub plus button](https://files.cdn.thinkific.com/file_uploads/1131165/images/11c/3e6/71a/1763762306438.png)

### 1.2 Create New Repository

1. Click on **"New repository"** from the dropdown menu.

![New repository option](https://files.cdn.thinkific.com/file_uploads/1131165/images/728/828/5ac/1763762306474.png)

### 1.3 Configure Repository Settings

1. Enter a **repository name** (e.g., `llm-bootcamp-project`).
2. Keep the repository as **"Public"**.
3. Click the green **"Create repository"** button at the bottom.

![Create repository](https://files.cdn.thinkific.com/file_uploads/1131165/images/84a/1ff/b98/1763762306014.png)

---

## Step 2: Uploading Project Files

### 2.1 Download Project from JupyterLab

1. In JupyterLab, right-click on the **`project_code`** folder.
2. Make a folder inside your computer so that you can download into it.
3. Click **"Download"**.

![Download from JupyterLab](https://files.cdn.thinkific.com/file_uploads/1131165/images/269/432/966/1763762304270.png)

### 2.2 Save to Local Computer

1. Create a folder on your computer for the project.
2. Select the folder you just created and click **"Select Folder"**.

![Select folder](https://files.cdn.thinkific.com/file_uploads/1131165/images/32e/d81/ed1/1763762304012.png)

### 2.3 Upload to GitHub Repository

1. In your GitHub repository, click **"uploading an existing file"**.

   ![Upload existing file](https://files.cdn.thinkific.com/file_uploads/1131165/images/a9d/87b/413/1763762305941.png)

2. Click **"choose your files"** to upload your project.

   ![Choose files](https://files.cdn.thinkific.com/file_uploads/1131165/images/82c/da9/418/1763762303629.png)

3. Navigate to the folder where you saved the project.
4. Press **Ctrl + A** to select all files and folders.
5. Drag and drop all items into the repository.
6. Click **"Cancel"** after dragging and dropping.

   ![Drag and drop files](https://files.cdn.thinkific.com/file_uploads/1131165/images/72f/1fb/a38/1763762305107.png)

### 2.4 Commit Changes

1. After files are uploaded, click **"Commit changes"**.

![Commit changes](https://files.cdn.thinkific.com/file_uploads/1131165/images/e92/37f/646/1763762303600.png)

---

## Step 3: Setting Up Streamlit Cloud

### 3.1 Access Streamlit Cloud

1. Go to [Streamlit Cloud](https://share.streamlit.io/).

![Streamlit Cloud homepage](https://files.cdn.thinkific.com/file_uploads/1131165/images/cd7/0e2/428/1763762304335.png)

### 3.2 Sign In

1. Click **"Continue to sign-in"**.

   ![Continue to sign in](https://files.cdn.thinkific.com/file_uploads/1131165/images/f4d/1f7/786/1763762306051.png)

2. Select **"Continue with GitHub"** (since we created a GitHub
   repository).

   ![Sign in options](https://files.cdn.thinkific.com/file_uploads/1131165/images/1f9/118/032/1763762303308.png)

### 3.3 Log In to GitHub

1. Enter your GitHub **username** and **password**.
2. Click **"Sign in"**.

![GitHub login](https://files.cdn.thinkific.com/file_uploads/1131165/images/005/0d7/b7b/1763762303453.png)

> **Note:** If this option doesn't appear or an error occurs, try
> refreshing the page — this should log you into Streamlit with your
> GitHub account.

---

## Step 4: Deploy on Streamlit Cloud

### 4.1 Create New App

1. After logging in, click **"Create app"** in the top right corner.

![Create app button](https://files.cdn.thinkific.com/file_uploads/1131165/images/74f/e17/868/1763762303733.png)

### 4.2 Choose Deployment Option

1. Select **"Deploy a public app from GitHub"**.

![Deploy from GitHub](https://files.cdn.thinkific.com/file_uploads/1131165/images/991/f06/c22/1763762305972.png)

### 4.3 Configure Deployment Settings

After authorization, fill in the following details:

1. **Repository:** Select the repository where you uploaded your code.
2. **Branch:** Select the branch (default is **"main"**).
3. **Main file path:** Enter **`Home.py`**.
4. Click **"Deploy!"**.

![Deployment configuration](https://files.cdn.thinkific.com/file_uploads/1131165/images/bc5/74c/4f4/1763762304121.png)

> **Note:** Deployment will take a few minutes. Please be patient!

### 4.4 Access Your Deployed App

1. Before accessing your app, ensure the correct Python version is
   selected:

   - Go to **App Settings → General**.

     ![App Settings General](https://files.cdn.thinkific.com/file_uploads/1131165/images/363/d5e/b33/1774638857799.png)

   - Change the Python version from **3.14 (default)** to **3.11**, as
     shown in the image below.

     ![Change Python version](https://files.cdn.thinkific.com/file_uploads/1131165/images/03d/f68/30c/1774638923429.png)

   - Save the changes.

2. Once updated:

   - Your app will be accessible from the **"App URL"** shown on the page.
   - Click the link to access your deployed Streamlit app.
   - Share this URL with others to showcase your project!

---

## Best Practices

### Security

- ❌ **Never** hardcode API keys in your code.
- ✅ Use Streamlit's secrets management for sensitive data.
- ✅ Let users enter their own API keys in the app.

### Performance

- Keep your app lightweight.
- Optimize data loading.
- Use caching (`@st.cache_data`) for expensive operations.

### Maintenance

- Regularly update dependencies.
- Monitor app usage and errors.
- Keep your GitHub repository organized.

---

## Additional Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Streamlit Cloud Documentation](https://docs.streamlit.io/streamlit-community-cloud)
