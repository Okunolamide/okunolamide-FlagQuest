# Hidden Admin Panel
**Category:** Web · **Difficulty:** Easy · **Author:** OLAMIDE

**Description:** Can you bypass the login on this tiny site and reach the admin page?  
The flag is stored server-side and displayed only after successful authentication.

**Deploy (Local):**
```bash
docker compose up --build -d
# open http://127.0.0.1:1337
```

**Intended Solve:** Use classic SQL Injection to bypass authentication.  
**Flag Format:** `HTB{...}`  
**Flag:** _Hidden in container env (FLAG). Default: HTB{SQLi_bypass_admin_panel}_