"""
Knowledge Base Documents for ABC Technologies Customer Support System.
These documents are used by the RAG pipeline to retrieve relevant information.
"""

COMPANY_POLICY_DOCUMENT = """
COMPANY POLICY DOCUMENT - ABC Technologies

1. REFUND POLICY
   - Refund requests must be submitted within 30 days of the billing date.
   - Annual subscription refunds are prorated based on unused months.
   - Monthly subscriptions are non-refundable after 7 days of billing.
   - Refund approvals require review by a human supervisor.
   - Approved refunds are processed within 5-7 business days.

2. SUBSCRIPTION CANCELLATION POLICY
   - Customers can cancel subscriptions at any time.
   - Cancellations take effect at the end of the current billing cycle.
   - Data is retained for 90 days after cancellation.
   - Cancellation requests must be reviewed by a human supervisor.

3. ACCOUNT CLOSURE POLICY
   - Account closure requests require human supervisor approval.
   - All data is permanently deleted 90 days after closure.
   - Customers receive a data export before closure if requested.

4. COMPENSATION POLICY
   - Compensation may be offered for service outages exceeding 4 hours.
   - Compensation takes the form of account credits or subscription extensions.
   - All compensation requests require human supervisor approval.

5. ESCALATION POLICY
   - Unresolved issues after 3 support interactions are escalated to management.
   - Escalations are handled within 24 hours by a senior support agent.

6. SUPPORT HOURS
   - Standard support: Monday to Friday, 9 AM to 6 PM EST.
   - Emergency technical support: 24/7 for critical system outages.

7. DATA PRIVACY
   - Customer data is encrypted at rest and in transit.
   - ABC Technologies complies with GDPR and CCPA regulations.
   - Data is never sold to third parties.
"""

PRICING_GUIDE = """
PRICING GUIDE - ABC Technologies

1. SUBSCRIPTION PLANS

   STARTER PLAN - $29/month or $290/year (save 17%)
   - Up to 5 users
   - 10 GB cloud storage
   - Basic reporting
   - Email support
   - Core business management features

   PROFESSIONAL PLAN - $79/month or $790/year (save 17%)
   - Up to 25 users
   - 100 GB cloud storage
   - Advanced analytics and reporting
   - Priority email and chat support
   - All Starter features
   - API access
   - Custom integrations

   ENTERPRISE PLAN - $199/month or $1990/year (save 17%)
   - Unlimited users
   - 1 TB cloud storage
   - Custom analytics
   - 24/7 dedicated support
   - All Professional features
   - Custom branding
   - SLA guarantee (99.9% uptime)
   - Dedicated account manager

2. ADD-ONS
   - Extra storage: $5/month per 10 GB
   - Additional API calls: $0.01 per 1,000 calls beyond plan limit
   - Custom integrations: Starting at $500 one-time fee

3. FREE TRIAL
   - 14-day free trial available for all plans.
   - No credit card required.
   - Full feature access during trial.

4. DISCOUNTS
   - Non-profit organizations: 30% discount
   - Educational institutions: 40% discount
   - Startups (< 2 years old): 20% discount for first year

5. PAYMENT METHODS
   - Credit/Debit cards (Visa, MasterCard, American Express)
   - Bank transfer (ACH/Wire)
   - PayPal
   - Invoice payment (Enterprise only)
"""

TECHNICAL_MANUAL = """
TECHNICAL MANUAL - ABC Technologies

1. SYSTEM REQUIREMENTS
   - Operating System: Windows 10+, macOS 10.14+, Ubuntu 18.04+
   - Browser: Chrome 90+, Firefox 88+, Safari 14+, Edge 90+
   - Internet: Minimum 5 Mbps connection
   - RAM: 4 GB minimum, 8 GB recommended

2. INSTALLATION GUIDE
   Step 1: Visit app.abctechnologies.com
   Step 2: Click "Download" for your operating system
   Step 3: Run the installer with administrator privileges
   Step 4: Follow the on-screen setup wizard
   Step 5: Log in with your account credentials

3. COMMON ERRORS AND SOLUTIONS

   ERROR: Application crashes when uploading files
   CAUSE: File size exceeds limit or unsupported format
   SOLUTION:
   - Ensure file size is under 100 MB per upload
   - Supported formats: PDF, DOCX, XLSX, PNG, JPG, CSV
   - Clear browser cache and retry
   - Disable browser extensions and retry
   - Check internet connection stability

   ERROR: Login problems / Cannot access account
   CAUSE: Incorrect credentials, account locked, or session expired
   SOLUTION:
   - Use the "Forgot Password" link on the login page
   - Check for CAPS LOCK being enabled
   - Clear cookies and browser cache
   - Try a different browser
   - Contact support if account is locked after 5 failed attempts

   ERROR: Application running slowly
   CAUSE: High server load or local resource issues
   SOLUTION:
   - Check system requirements
   - Close other running applications
   - Clear browser cache
   - Check the status page at status.abctechnologies.com

   ERROR: Data not syncing
   CAUSE: Network connectivity issues or sync conflict
   SOLUTION:
   - Check internet connection
   - Log out and log back in
   - Use the manual sync button in Settings > Data Management
   - Contact support if issue persists

4. CONFIGURATION GUIDE
   - API keys: Found in Settings > Developer > API Keys
   - Webhook setup: Settings > Integrations > Webhooks
   - SSO configuration: Settings > Security > Single Sign-On
   - Two-factor authentication: Settings > Security > 2FA

5. INTEGRATIONS
   - Salesforce, HubSpot, Zapier, Slack, Microsoft Teams
   - REST API documentation: docs.abctechnologies.com/api

6. BACKUP AND RECOVERY
   - Automatic daily backups at 2 AM UTC
   - Manual backups available in Settings > Data Management
   - Point-in-time recovery available for Enterprise plan
"""

FAQ_DOCUMENT = """
FREQUENTLY ASKED QUESTIONS - ABC Technologies

Q: How do I reset my password?
A: Go to the login page and click "Forgot Password". Enter your email address and you will receive a password reset link within 5 minutes. The link expires after 24 hours. If you don't receive the email, check your spam folder or contact support.

Q: How do I activate my account?
A: After registering, check your email for an activation link. Click the link to activate your account. If the link has expired, request a new one from the login page by clicking "Resend Activation Email".

Q: Can I change my subscription plan?
A: Yes, you can upgrade or downgrade your plan at any time from Settings > Billing > Change Plan. Upgrades take effect immediately. Downgrades take effect at the end of the current billing cycle.

Q: How do I add more users to my account?
A: Go to Settings > Team Management > Invite Users. Enter the email addresses of the users you want to invite. They will receive an invitation email to join your account.

Q: What payment methods do you accept?
A: We accept Visa, MasterCard, American Express, PayPal, and bank transfers (ACH/Wire). Enterprise customers can also pay by invoice.

Q: How do I request a refund?
A: Contact our billing support team at billing@abctechnologies.com or through the support portal. Refund requests are reviewed within 2 business days. Please note that refunds require supervisor approval.

Q: Is my data secure?
A: Yes. All data is encrypted using AES-256 encryption at rest and TLS 1.3 in transit. We comply with GDPR, CCPA, and SOC 2 Type II standards.

Q: How do I export my data?
A: Go to Settings > Data Management > Export Data. You can export data in CSV, JSON, or PDF format. Data exports for account closures are processed within 48 hours.

Q: What is your uptime guarantee?
A: Enterprise plan customers receive a 99.9% uptime SLA. We publish real-time system status at status.abctechnologies.com.

Q: How do I contact support?
A: You can reach us through:
   - Live chat: Available on our website during business hours
   - Email: support@abctechnologies.com
   - Phone: 1-800-ABC-TECH (Enterprise customers only)
   - Support portal: help.abctechnologies.com

Q: Can I use ABC Technologies on mobile?
A: Yes, we offer iOS and Android apps available on the App Store and Google Play Store. The mobile app provides access to core features.

Q: How do I cancel my subscription?
A: Go to Settings > Billing > Cancel Subscription. Alternatively, contact billing support. Cancellations take effect at the end of your current billing period. Please note that cancellations require supervisor review.
"""

# All documents as a dictionary for easy access
ALL_DOCUMENTS = {
    "Company Policy Document": COMPANY_POLICY_DOCUMENT,
    "Pricing Guide": PRICING_GUIDE,
    "Technical Manual": TECHNICAL_MANUAL,
    "FAQ Document": FAQ_DOCUMENT
}
