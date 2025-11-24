from dotenv import load_dotenv
import os
import base64
import pickle
from pathlib import Path
from google.oauth2.credentials import Credentials
from google.oauth2.service_account import Credentials as ServiceAccountCredentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

load_dotenv()

# Gmail API scopes
GMAIL_SCOPES = ['https://www.googleapis.com/auth/gmail.send']
CREDENTIALS_PATH = Path('credentials/credentials-gmail.json')
TOKEN_PATH = Path('token.pickle')


def authenticate_gmail():
    """Authenticate with Gmail API using OAuth2."""
    creds = None
    
    # Load existing token if available
    if TOKEN_PATH.exists():
        with open(TOKEN_PATH, 'rb') as token:
            creds = pickle.load(token)
    
    # If no valid credentials, get new ones
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not CREDENTIALS_PATH.exists():
                raise FileNotFoundError(
                    "credentials.json not found. Please set up Gmail OAuth first.\n"
                    "See: https://developers.google.com/gmail/api/quickstart/python"
                )
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_PATH, GMAIL_SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Save credentials for next use
        with open(TOKEN_PATH, 'wb') as token:
            pickle.dump(creds, token)
    
    return creds


def get_gmail_client():
    """Get authenticated Gmail client."""
    creds = authenticate_gmail()
    return build("gmail", "v1", credentials=creds)


def send_email(
    to_email: str,
    customer_name: str,
    coupon_code: str,
    discount_amount: str,
    reason: str = "order delay compensation"
) -> dict:
    """Send coupon code email to customer via Gmail API.
    
    Args:
        to_email (str): Customer's email address
        customer_name (str): Customer's name
        coupon_code (str): Generated coupon code
        discount_amount (str): Discount amount (e.g., "$5 off")
        reason (str): Reason for coupon (default: "order delay compensation")
    
    Returns:
        dict: Status of email sending
    """
    try:
        client = get_gmail_client()
        
        # Create email message
        message = MIMEMultipart("alternative")
        subject = f"🎉 Compensation Coupon: {coupon_code}"
        message["Subject"] = subject
        message["To"] = to_email
        message["From"] = "me"  # Gmail API sends as authenticated user
        
        # HTML content
        html_content = f"""
        <html>
            <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                    
                    <h2 style="color: #2c3e50;">We're Sorry For The Delay</h2>
                    
                    <p>Hi {customer_name},</p>
                    
                    <p>We sincerely apologize for the delay in delivering your order. We understand how frustrating this must be, and we want to make it right.</p>
                    
                    <p><strong>As a gesture of goodwill, we're offering you a compensation coupon:</strong></p>
                    
                    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 30px; border-radius: 10px; text-align: center; margin: 30px 0;">
                        <p style="font-size: 14px; color: white; margin: 0 0 10px 0;">YOUR COMPENSATION COUPON</p>
                        <p style="font-size: 48px; font-weight: bold; color: #fff; margin: 0; letter-spacing: 3px; font-family: monospace;">
                            {coupon_code}
                        </p>
                        <p style="font-size: 20px; color: #fff; margin: 15px 0 0 0;"><strong>{discount_amount} OFF</strong></p>
                    </div>
                    
                    <div style="background-color: #e8f5e9; padding: 20px; border-left: 5px solid #27ae60; margin: 20px 0; border-radius: 4px;">
                        <p><strong>Reason for Coupon:</strong> {reason.capitalize()}</p>
                        <p style="margin: 10px 0 0 0; font-size: 14px; color: #555;">
                            This coupon can be used on your next purchase as our apology for the inconvenience.
                        </p>
                    </div>
                    
                    <p style="margin-top: 20px;">
                        We're working hard to ensure faster delivery going forward. Thank you for your patience and understanding.
                    </p>
                    
                    <p style="margin-top: 30px;">
                        Best regards,<br/>
                        <strong>Customer Support Team</strong>
                    </p>
                    
                </div>
            </body>
        </html>
        """
        
        # Plain text version
        text_content = f"""
        We're Sorry For The Delay

        Hi {customer_name},

        We apologize for the delay in delivering your order.

        COMPENSATION COUPON: {coupon_code}
        DISCOUNT: {discount_amount} OFF

        Reason: {reason}

        Use this coupon on your next purchase.

        Thank you for your patience.

        Best regards,
        Customer Support Team
        """
        
        # Attach versions
        part1 = MIMEText(text_content, "plain")
        part2 = MIMEText(html_content, "html")
        message.attach(part1)
        message.attach(part2)
        
        # Send email
        raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode()
        send_message = {'raw': raw_message}
        
        result = client.users().messages().send(userId='me', body=send_message).execute()
        
        return {
            'success': True,
            'to_email': to_email,
            'customer_name': customer_name,
            'coupon_code': coupon_code,
            'discount_amount': discount_amount,
            'message_id': result.get('id'),
            'message': f'✅ Compensation coupon {coupon_code} sent to {to_email}',
            'status': 'sent'
        }
        
    except FileNotFoundError as e:
        return {
            'success': False,
            'error': str(e),
            'to_email': to_email
        }
    except Exception as e:
        return {
            'success': False,
            'error': f'Failed to send email: {str(e)}',
            'to_email': to_email
        }