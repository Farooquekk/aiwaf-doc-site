import os
from allauth.account.adapter import DefaultAccountAdapter
from django.conf import settings
from email.mime.image import MIMEImage

class CustomAccountAdapter(DefaultAccountAdapter):

    def render_mail(self, template_prefix, email, context, headers=None):
        # 1. Let allauth render the HTML and TXT templates as usual
        msg = super().render_mail(template_prefix, email, context, headers=headers)
        
        # 2. Attach the local logo as an inline CID attachment
        logo_path = os.path.join(settings.BASE_DIR, 'static', 'images', 'logo.png')
        
        if os.path.exists(logo_path):
            with open(logo_path, 'rb') as f:
                img = MIMEImage(f.read())
                img.add_header('Content-ID', '<waf_logo>')
                img.add_header('Content-Disposition', 'inline', filename='logo.png')
                msg.attach(img)
                
        return msg