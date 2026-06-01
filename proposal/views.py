from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.core.mail import send_mail
from django.conf import settings
import json


@csrf_exempt
@require_http_methods(["POST"])
def send_yes(request):
    """Handle 'YES' response and send email notification"""
    try:
        data = json.loads(request.body)
        
        # Email content
        subject = '💖 She Said YES! 💖'
        html_message = '''
        <div style="font-family: 'Playfair Display', serif; text-align: center; padding: 40px; background: linear-gradient(135deg, #1a0a14 0%, #0a0a0a 100%); color: #fff;">
          <h1 style="font-size: 48px; margin-bottom: 20px;">🥰 SHE SAID YES! 🥰</h1>
          <p style="font-size: 18px; color: #f8b4d9; margin-bottom: 30px;">
            The most beautiful moment of my life just happened!
          </p>
          <div style="background: rgba(248,180,217,0.1); border: 2px solid #e91e8c; border-radius: 16px; padding: 30px; margin: 20px 0;">
            <p style="font-size: 16px; line-height: 1.8; color: #ddd;">
              From this day forward,<br>
              I choose you — your laughter,<br>
              your silences, your storms and your sunshine.<br>
              All of you. Always.
            </p>
          </div>
          <p style="font-size: 24px; margin-top: 30px; color: #e91e8c;">💕 Forever with you 💕</p>
        </div>
        '''
        
        # Send email
        send_mail(
            subject,
            'She said YES!',
            settings.EMAIL_HOST_USER,
            [settings.RECIPIENT_EMAIL],
            html_message=html_message,
            fail_silently=False,
        )
        
        return JsonResponse({
            'success': True,
            'message': 'Email sent successfully! 💕'
        })
    
    except Exception as e:
        print(f"Error: {str(e)}")
        return JsonResponse({
            'success': False,
            'message': f'Error sending email: {str(e)}'
        }, status=500)


@csrf_exempt
@require_http_methods(["POST"])
def send_no(request):
    """Handle 'NO' response and send email notification"""
    try:
        data = json.loads(request.body)
        
        # Email content
        subject = '😢 She Said NO 😢'
        html_message = '''
        <div style="font-family: 'Playfair Display', serif; text-align: center; padding: 40px; background: linear-gradient(135deg, #1a0a0a 0%, #0a0a0a 100%); color: #fff;">
          <h1 style="font-size: 48px; margin-bottom: 20px;">😢 She Said NO 😢</h1>
          <p style="font-size: 18px; color: #999; margin-bottom: 30px;">
            The moment didn't go as planned...
          </p>
          <p style="font-size: 16px; color: #ddd;">But every moment with her is still precious.</p>
        </div>
        '''
        
        # Send email
        send_mail(
            subject,
            'She said NO',
            settings.EMAIL_HOST_USER,
            [settings.RECIPIENT_EMAIL],
            html_message=html_message,
            fail_silently=False,
        )
        
        return JsonResponse({
            'success': True,
            'message': 'Email sent successfully'
        })
    
    except Exception as e:
        print(f"Error: {str(e)}")
        return JsonResponse({
            'success': False,
            'message': f'Error sending email: {str(e)}'
        }, status=500)
