# WordPress Deployment Guide for finaxisbd.com

## Current Status
✅ Domain name replaced: `finaxisglobal.ae` → `finaxisbd.com`
✅ Theme folder references updated: `finaxisglobal` → `finaxisbd`
✅ All HTML files updated with new domain

## Important: WordPress Database URLs

The HTML files now have the correct domain (`finaxisbd.com`), but when you deploy to WordPress, you **MUST** update the WordPress database URLs. WordPress stores URLs in the database, and static HTML files won't update the database.

## Deployment Steps

### Option 1: Using WordPress Admin (Recommended)

1. **Install WordPress** on your server with domain `finaxisbd.com`

2. **Upload Files**
   - Upload all files via FTP/SFTP to your WordPress root directory
   - Ensure file permissions are correct (folders: 755, files: 644)

3. **Update WordPress Database URLs**
   - Install the plugin: **"Better Search Replace"** or **"Search Replace DB"**
   - Go to Tools → Better Search Replace
   - Search for: `finaxisglobal.ae`
   - Replace with: `finaxisbd.com`
   - Select all tables
   - Run the replacement
   - **IMPORTANT:** Backup your database first!

4. **Update wp-config.php**
   ```php
   define('WP_HOME','https://finaxisbd.com');
   define('WP_SITEURL','https://finaxisbd.com');
   ```

5. **Activate Theme**
   - Go to Appearance → Themes
   - Activate "Finaxis BD" theme

### Option 2: Using WP-CLI (Advanced)

If you have SSH access and WP-CLI installed:

```bash
# Search and replace in database
wp search-replace 'finaxisglobal.ae' 'finaxisbd.com' --all-tables

# Update site URLs
wp option update home 'https://finaxisbd.com'
wp option update siteurl 'https://finaxisbd.com'
```

### Option 3: Manual Database Update

1. Export your database
2. Open the SQL file in a text editor
3. Find and replace: `finaxisglobal.ae` → `finaxisbd.com`
4. Import the updated database

## For Local Development

If you want to test locally before deploying:

### Option A: Use Local WordPress Environment
1. Install **Local by Flywheel**, **MAMP**, or **XAMPP**
2. Create a local WordPress site
3. Map the domain to `finaxisbd.local` or `localhost`
4. Update wp-config.php for local URLs

### Option B: Use Relative Paths (Temporary)
Run the `make_local_paths.py` script to convert absolute URLs to relative paths:
```bash
python3 make_local_paths.py
```

**Note:** This is only for local testing. You'll need to restore absolute URLs before production deployment.

## Theme Structure
- **Parent Theme:** `wp-content/themes/finaxisglobal-framework/` (unchanged)
- **Child Theme:** `wp-content/themes/finaxisbd/` (updated from finaxisglobal)

## Verification Checklist

After deployment, verify:
- [ ] Site loads at `https://finaxisbd.com`
- [ ] CSS files load correctly
- [ ] Images display properly
- [ ] All internal links work
- [ ] Theme is activated
- [ ] No broken asset paths
- [ ] Database URLs are updated

## Troubleshooting

### CSS/Images Not Loading
1. Check file permissions (folders: 755, files: 644)
2. Verify theme folder exists: `wp-content/themes/finaxisbd/`
3. Check browser console for 404 errors
4. Clear WordPress cache if using caching plugin

### Database Connection Issues
- Verify `wp-config.php` database credentials
- Check database user permissions
- Ensure database exists

### Mixed Content (HTTP/HTTPS)
- Ensure SSL certificate is installed
- Update all URLs to use `https://`
- Check WordPress settings for site URL

## Support

For issues, check:
- WordPress error logs: `wp-content/debug.log`
- Server error logs
- Browser developer console

## Files Modified
- All `.html` files: Domain updated
- Theme references: Updated to `finaxisbd`
- Scripts created:
  - `replace_domain.py` - Domain replacement script
  - `fix_theme_paths.py` - Theme path fixer
  - `make_local_paths.py` - Local development helper

