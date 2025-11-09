# Finaxis BD Website Setup Guide

## Overview
This is a WordPress website for **Finaxis BD** (finaxisbd.com), based on the structure and design of finaxisglobal.ae.

## Prerequisites
- PHP 7.4 or higher
- MySQL 5.7 or higher
- Apache/Nginx web server
- WordPress 6.0 or higher

## Installation Steps

### 1. Download WordPress Core
Download the latest WordPress from https://wordpress.org/download/ and extract to the root directory.

### 2. Database Setup
1. Create a MySQL database named `finaxisbd_db`
2. Create a database user with full privileges
3. Update `wp-config.php` with your database credentials:
   ```php
   define('DB_NAME', 'finaxisbd_db');
   define('DB_USER', 'your_db_user');
   define('DB_PASSWORD', 'your_db_password');
   define('DB_HOST', 'localhost');
   ```

### 3. Theme Installation
The theme files are already in place:
- Parent Theme: `wp-content/themes/finaxisglobal-framework/`
- Child Theme: `wp-content/themes/finaxisbd/`

### 4. Required Plugins
Install these plugins via WordPress admin:
- **Elementor** (Free & Pro)
- **Essential Addons for Elementor**
- **Cookie Law Info**
- **WP WhatsApp Chat**
- **Yoast SEO** (recommended)

### 5. Website Configuration
1. Complete WordPress installation by visiting `/wp-admin/install.php`
2. Set site title to "Finaxis BD"
3. Set tagline to "Building wealth, creating futures"
4. Set permalink structure to "Post name"

### 6. Import Content
1. Create pages listed in `database-structure.sql`
2. Set up menus:
   - Primary Menu: Services, Industries, People, Insights, About, Contact
   - Footer Menu: Services, Inside, Thinking, Legal
3. Configure Elementor templates for each page

### 7. Update Branding
All references to "Finaxis Global" have been updated to "Finaxis BD" and domain changed to finaxisbd.com

### 8. Media Assets
Media files are located in `wp-content/uploads/`. Ensure all paths are correct after domain change.

## Page Structure

### Main Pages:
- **Home** (/)
- **Services** (/practice-areas/)
- **Industries** (/industries/)
- **People** (/our-people/)
- **Insights** (/insights/)
- **About** (/about/)
- **Contact** (/contact/)

### Service Pages:
- Corporate Tax, VAT, Excise Tax, International Tax, Transfer Pricing
- Accounting & Bookkeeping, Management Consultancy, Corporate Finance
- External Audit, Internal Audit, ISO Consultation
- Restaurant Audit & Risk Management
- ESR, UBO, Tax Residency
- Technology & Digital, Private Client Services

### Industry Pages:
- Financial Services, Financial Institutions
- Healthcare & Pharmaceuticals, Education
- Medical Devices & Technology
- Retail & E-commerce
- Energy and Utilities
- Hospitality and Tourism
- Automotive & Transportation

## Development Notes

### Theme Customization
- The theme uses Elementor for page building
- Custom CSS can be added in `wp-content/themes/finaxisbd/style.css`
- Functions can be modified in `wp-content/themes/finaxisbd/functions.php`

### Branding Colors
- Primary: #374B47
- Accent: #0975B5
- Secondary: #5F6567
- Background: #FFFFFF

### Fonts
- Primary Font: Geologica (loaded in theme)
- Body Font: Helvetica

## Support
For theme support, contact: support@finaxisbd.com

## License
GPL v2 or later
