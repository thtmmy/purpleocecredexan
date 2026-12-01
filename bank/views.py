from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate, get_user_model
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.template.loader import render_to_string
from django.contrib.sites.shortcuts import get_current_site
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import EmailMessage
from django.db.models.query_utils import Q
from .forms import UserRegistrationForm, UserLoginForm, SetPasswordForm, PasswordResetForm
from .decorators import user_not_authenticated
from .tokens import account_activation_token
from .models import *
from .forms import *
from django.http import HttpResponse
from django.utils.crypto import get_random_string
# Create your views here.


def activate(request, uidb64, token):
    User = get_user_model()
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except:
        user = None

    if user is not None and account_activation_token.check_token(user, token):
        user.is_active = True
        user.save()

        messages.success(request, "Thank you for your email confirmation. Now you can login your account.")
        return redirect('login')
    else:
        messages.error(request, "Activation link is invalid!")

    return redirect('login')



def activateEmail(request, user, to_email):
    mail_subject = "Activate your user account."
    message = render_to_string("bank/template_activate_account.html", {
        'user': user.username,
        'domain': get_current_site(request).domain,
        'uid': urlsafe_base64_encode(force_bytes(user.pk)),
        'token': account_activation_token.make_token(user),
        "protocol": 'https' if request.is_secure() else 'http'
    })
    email = EmailMessage(mail_subject, message, to=[to_email])
    if email.send():
        messages.success(request, f'Dear <b>{user}</b>, please go to you email <b>{to_email}</b> inbox and click on \
                received activation link to confirm and complete the registration. <b>Note:</b> Check your spam folder.')
    else:
        messages.error(request, f'Problem sending email to {to_email}, check if you typed it correctly.')

def template_activate_account(request):
    context = {}
    return render (request, "bank/template-activate-account.html", context)

def home( request):
    return render (request, 'bank/home.html') 

def about( request):
    return render (request, 'bank/about.html') 


def contact( request):
    return render (request, 'bank/contact.html') 

def account_details( request):
    return render (request, 'bank/account-details.html') 

def account( request):
    return render (request, 'bank/account.html') 

@login_required (login_url = "login")
def bill( request):
    return render (request, 'bank/bill.html') 

def business_loan( request):
    return render (request, 'bank/business-loan.html') 

def car_loan( request):
    return render (request, 'bank/car-loan.html') 

def card( request):
    return render (request, 'bank/card.html') 

@login_required (login_url = "login")
def cards( request):
    card = request.user.card
    form = CardForm (instance = card)

    if request.method == 'POST':
        form = CardForm (request.POST, request.FILES, instance = card)
        if form.is_valid ():
            form.save ()

    context = {'form': form}
    return render (request, 'bank/cards.html', context) 

def career_single( request):
    return render (request, 'bank/career-single.html') 

 
@login_required (login_url = "login")
def change_password( request):
    return render (request, 'bank/change-password.html') 

@login_required (login_url = "login")
def coin_details( request):
    return render (request, 'bank/coin-details.html') 

@login_required (login_url = "login")
def pin_validation( request):
    pin = request.user.pin
    form = PinForm (instance = pin)

    if request.method == 'POST':
        form = PinForm (request.POST, request.FILES, instance = pin)
        if form.is_valid ():
            form.save ()

    context = {'form': form}
    return render (request, 'bank/pin-validation.html', context) 

@login_required (login_url = "login")
def crypto_send( request):
    return render (request, 'bank/crypto-send.html') 

@login_required (login_url = "login")
def crypto_transaction( request):
    return render (request, 'bank/crypto-transaction.html') 

@login_required (login_url = "login")
def crypto_view_transaction( request):
    return render (request, 'bank/crypto-view-transaction.html') 

@login_required (login_url = "login")
def crypto_withdraw( request):
    return render (request, 'bank/crypto-withdraw.html') 

@login_required (login_url = "login")
def crypto( request):
    return render (request, 'bank/crypto.html') 

@login_required (login_url = "login")
def dashboard( request):
    return render (request, 'bank/dashboard.html') 

def educations_loan( request):
    return render (request, 'bank/educations-loan.html') 

@login_required (login_url = "login")
def forgot_password( request):
    return render (request, 'bank/forgot-password.html') 

@login_required (login_url = "login")
def help( request):
    return render (request, 'bank/help.html') 

def home_loan( request):
    return render (request, 'bank/home-loan.html') 

def home( request):
    return render (request, 'bank/home.html') 

def insight( request):
    return render (request, 'bank/insight.html') 

@login_required (login_url = "login")
def make_payment( request):
    return render (request, 'bank/make-payment.html') 

@login_required (login_url = "login")
def my_account( request):
    profile = request.user.profile
    form = ProfileForm (instance = profile)

    if request.method == 'POST':
        form = ProfileForm (request.POST, request.FILES, instance = profile)
        if form.is_valid ():
            form.save ()

    context = {'form': form}
    return render (request, 'bank/my-account.html', context)

@login_required (login_url = "login")
def my_portfolio( request):
    return render (request, 'bank/my-portfolio.html') 

@login_required (login_url = "login")
def news_update_details( request):
    return render (request, 'bank/news-update-details.html') 

@login_required (login_url = "login")
def news_update( request):
    return render (request, 'bank/news-update.html') 

@login_required (login_url = "login")
def notification( request):
    return render (request, 'bank/notification.html') 

@login_required (login_url = "login")
def otp( request):
    return render (request, 'bank/otp.html') 

@login_required (login_url = "login")
def pay_successfully( request):
    return render (request, 'bank/pay-successfully.html') 


def personal_identity( request):

    return render (request, 'bank/personal-identity.html') 

def personal_loan( request):
    return render (request, 'bank/personal-loan.html') 

def preloader( request):
    return render (request, 'bank/preloader.html') 

def privacy_policy( request):
    return render (request, 'bank/privacy-policy.html') 

def product( request):
    return render (request, 'bank/product.html') 

@login_required (login_url = "login")
def profile( request):
    return render (request, 'bank/profile.html') 


@user_not_authenticated
def register(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save(commit=True)
            user.is_active = True
            user.save()

            messages.success(request, "Registration successful. You can now log in.")
            return redirect('login')

        else:
            for error in list(form.errors.values()):
                messages.error(request, error)

    else:
        form = UserRegistrationForm()

    return render(
        request=request,
        template_name="bank/register.html",
        context={"form": form}
    )



@login_required
def custom_logout(request):
    logout(request)
    messages.info(request, "Logged out successfully!")
    return redirect("dashboard")

@user_not_authenticated
def custom_login(request):
    if request.method == "POST":
        form = UserLoginForm(request=request, data=request.POST)
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"],
            )
            if user is not None:
                login(request, user)
                messages.success(request, f"Hello <b>{user.username}</b>! You have been logged in")
                return redirect("signin-successfully")

        else:
            for key, error in list(form.errors.items()):
                if key == 'captcha' and error[0] == 'This field is required.':
                    messages.error(request, "You must pass the reCAPTCHA test")
                    continue
                
                messages.error(request, error) 

    form = UserLoginForm()

    return render(
        request=request,
        template_name="bank/login.html",
        context={"form": form}
        )

@login_required (login_url = "login")
def reset_password( request):
    return render (request, 'bank/reset-password.html') 

def secure( request):
    return render (request, 'bank/secure.html') 


def service( request):
    return render (request, 'bank/service.html') 

@login_required (login_url = "login")
def setting( request):
    return render (request, 'bank/setting.html') 

@login_required (login_url = "login")
def signin_successfully( request):
    return render (request, 'bank/signin-successfully.html') 

@login_required (login_url = "login")
def successfully_signin( request):
    return render (request, 'bank/successfully-signin.html') 

@login_required (login_url = "login")
def successfully_signup( request):
    return render (request, 'bank/successfully-signup.html') 

def terms_conditions( request):
    return render (request, 'bank/terms-conditions.html') 


from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Sum, DecimalField, Value
from django.db.models.functions import Coalesce
from decimal import Decimal

from .models import LocalBankTransfer



from decimal import Decimal
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Sum, Value, DecimalField
from django.db.models.functions import Coalesce

from .models import LocalBankTransfer, InternationalBankTransfer


from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Value, DecimalField
from django.db.models.functions import Coalesce
from django.shortcuts import render



from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Value, DecimalField
from django.db.models.functions import Coalesce
from django.shortcuts import render

from .models import (
    LocalBankTransfer,
    InternationalBankTransfer,
    DemoTransaction
)



from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Value, DecimalField
from django.db.models.functions import Coalesce
from django.shortcuts import render



from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Value, DecimalField
from django.db.models.functions import Coalesce
from django.shortcuts import render


@login_required
def transaction_history(request):

    local_transfers = LocalBankTransfer.objects.filter(
        user=request.user
    )

    international_transfers = InternationalBankTransfer.objects.filter(
        user=request.user
    )

    demo_transactions = DemoTransaction.objects.filter(
        user=request.user,
        is_demo=True
    )

    decimal_field = DecimalField(
        max_digits=15,
        decimal_places=2
    )

    zero = Value(
        Decimal('0.00'),
        output_field=decimal_field
    )

    # LOCAL TOTAL
    local_total = local_transfers.aggregate(
        total=Coalesce(Sum('amount'), zero)
    )['total']

    # INTERNATIONAL TOTAL
    international_total = international_transfers.aggregate(
        total=Coalesce(Sum('amount'), zero)
    )['total']

    # DEMO CREDITS
    demo_credit_total = demo_transactions.filter(
        direction='Credit'
    ).aggregate(
        total=Coalesce(Sum('amount'), zero)
    )['total']

    # DEMO DEBITS
    demo_debit_total = demo_transactions.filter(
        direction='Debit'
    ).aggregate(
        total=Coalesce(Sum('amount'), zero)
    )['total']

    # COMBINE TRANSACTIONS
    transfers = []

    # LOCAL TRANSFERS
    for item in local_transfers:
        item.transaction_source = 'local'

        # Actual local transfer date
        item.display_date = item.created_at

        # Date-only value for sorting
        item.sort_date = item.created_at.date()

        transfers.append(item)

    # INTERNATIONAL TRANSFERS
    for item in international_transfers:
        item.transaction_source = 'international'

        # Actual international transfer date
        item.display_date = item.created_at

        # Date-only value for sorting
        item.sort_date = item.created_at.date()

        transfers.append(item)

    # GENERATED DEMO TRANSACTIONS
    for item in demo_transactions:
        item.transaction_source = 'demo'

        # Randomly generated transaction date
        item.display_date = item.transaction_date

        # Date-only value for sorting
        item.sort_date = item.transaction_date

        transfers.append(item)

    # SORT ALL TRANSACTIONS BY DATE
    transfers.sort(
        key=lambda item: item.sort_date,
        reverse=True
    )

    total_transferred = (
        local_total + international_total
    )

    context = {
        'transfers': transfers,

        'local_total': local_total,
        'international_total': international_total,
        'total_transferred': total_transferred,

        'demo_credit_total': demo_credit_total,
        'demo_debit_total': demo_debit_total,
    }

    return render(
        request,
        'bank/transaction-history.html',
        context
    )



from decimal import Decimal, InvalidOperation
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import LocalBankTransfer


from decimal import Decimal, InvalidOperation
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .models import InternationalBankTransfer


@login_required
def withdraw(request):

    user = request.user

    transfers = InternationalBankTransfer.objects.filter(
        user=user
    ).order_by('-created_at')

    if request.method == 'POST':

        account_name = request.POST.get('account_name', '').strip()
        recipient_country = request.POST.get('recipient_country', '').strip()
        bank_name = request.POST.get('bank_name', '').strip()
        bank_address = request.POST.get('bank_address', '').strip()
        account_number = request.POST.get('account_number', '').strip()
        iban = request.POST.get('iban', '').strip()
        swift_code = request.POST.get('swift_code', '').strip()
        routing_number = request.POST.get('routing_number', '').strip()
        account_type = request.POST.get('account_type', '').strip()

        intermediary_bank_name = request.POST.get(
            'intermediary_bank_name', ''
        ).strip()

        intermediary_swift_code = request.POST.get(
            'intermediary_swift_code', ''
        ).strip().upper()

        transfer_type = request.POST.get('transfer_type', '').strip()

        amount_value = request.POST.get('amount', '').strip()
        currency = request.POST.get('currency', '').strip().upper()
        recipient_currency = request.POST.get(
            'recipient_currency', ''
        ).strip().upper()

        purpose = request.POST.get('purpose', '').strip()

        # Validate required fields
        if not all([
            account_name,
            recipient_country,
            bank_name,
            account_number,
            swift_code,
            account_type,
            transfer_type,
            amount_value,
            currency,
            recipient_currency
        ]):
            messages.error(request, 'Please complete all required fields.')
            return redirect('withdraw')

        # Validate amount
        try:
            amount = Decimal(amount_value)

            if not amount.is_finite() or amount <= Decimal('0.00'):
                raise InvalidOperation

            if amount.as_tuple().exponent < -2:
                raise InvalidOperation

        except (InvalidOperation, ValueError, TypeError):
            messages.error(
                request,
                'Please enter a valid withdraw amount.'
            )
            return redirect('withdraw')
        # Validate currencies
        if (
            len(currency) != 3 or not currency.isalpha()
            or len(recipient_currency) != 3
            or not recipient_currency.isalpha()
        ):
            messages.error(request, 'Please enter valid currency codes.')
            return redirect('withdraw')

        # Create withdraw request
        InternationalBankTransfer.objects.create(
            user=user,
            account_name=account_name,
            recipient_country=recipient_country,
            bank_name=bank_name,
            bank_address=bank_address,
            account_number=account_number,
            iban=iban,
            swift_code=swift_code,
            routing_number=routing_number,
            account_type=account_type,
            intermediary_bank_name=intermediary_bank_name,
            intermediary_swift_code=intermediary_swift_code,
            transfer_type=transfer_type,
            amount=amount,
            charge=Decimal('0.00'),
            currency=currency,
            recipient_currency=recipient_currency,
            exchange_rate=Decimal('1.000000'),
            purpose=purpose,
            status='Pending'
        )

        messages.success(
            request,
            'Your international withdraw request has been submitted successfully.'
        )

        return redirect('pin')

    context = {
        'transfers': transfers,
    }

    return render(request, 'bank/withdraw.html', context)


@login_required
def transfer(request):

    user = request.user

    transfers = LocalBankTransfer.objects.filter(user=user)

    if request.method == 'POST':

        bank_name = request.POST.get('bank_name', '').strip()
        account_name = request.POST.get('account_name', '').strip()
        routing_number = request.POST.get('routing_number', '').strip()
        account_number = request.POST.get('account_number', '').strip()
        account_type = request.POST.get('account_type', '').strip()
        transfer_type = request.POST.get('transfer_type', '').strip()
        amount_value = request.POST.get('amount', '').strip()
        purpose = request.POST.get('purpose', '').strip()

        # Validate required information
        if not all([
            bank_name,
            account_name,
            routing_number,
            account_number,
            account_type,
            transfer_type,
            amount_value
        ]):
            messages.error(request, 'Please complete all required fields.')
            return redirect('transfer')

        # Validate amount
        try:
            amount = Decimal(amount_value)

            if not amount.is_finite() or amount <= Decimal('0.00'):
                raise InvalidOperation

            if amount.as_tuple().exponent < -2:
                raise InvalidOperation

        except (InvalidOperation, ValueError, TypeError):
            messages.error(
                request,
                'Please enter a valid amount, such as 100 or 100.50.'
            )
            return redirect('transfer')

        # Validate routing number
        if not routing_number.isdigit() or len(routing_number) != 9:
            messages.error(request, 'Please enter a valid 9-digit routing number.')
            return redirect('transfer')

        # Validate account number
        if not account_number.isdigit() or not (4 <= len(account_number) <= 34):
            messages.error(request, 'Please enter a valid account number.')
            return redirect('transfer')

        # Validate account type
        if account_type not in ['Checking', 'Savings']:
            messages.error(request, 'Invalid account type.')
            return redirect('transfer')

        # Validate transfer type
        if transfer_type not in ['ACH', 'Wire']:
            messages.error(request, 'Invalid transfer type.')
            return redirect('transfer')

        # Create transfer request
        new_transfer = LocalBankTransfer.objects.create(
            user=user,
            bank_name=bank_name,
            account_name=account_name,
            routing_number=routing_number,
            account_number=account_number,
            account_type=account_type,
            transfer_type=transfer_type,
            amount=amount,
            charge=Decimal('0.00'),
            currency='USD',
            purpose=purpose,
            status='Pending'
        )

        messages.success(
            request,
            'Your local bank transfer request has been submitted successfully.'
        )

        return redirect('pin')

    context = {
        'transfers': transfers,
    }

    return render(request, 'bank/transfer.html', context)

@login_required
def password_change(request):
    user = request.user
    if request.method == 'POST':
        form = SetPasswordForm(user, request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your password has been changed")
            return redirect('login')
        else:
            for error in list(form.errors.values()):
                messages.error(request, error)

    form = SetPasswordForm(user)
    return render(request, 'bank/change-password.html', {'form': form})


@user_not_authenticated
def reset_password(request):
    if request.method == 'POST':
        form = PasswordResetForm(request.POST)
        if form.is_valid():
            user_email = form.cleaned_data['email']
            associated_user = get_user_model().objects.filter(Q(email=user_email)).first()
            if associated_user:
                subject = "Password Reset request"
                message = render_to_string("bank/template_reset_password.html", {
                    'user': associated_user,
                    'domain': get_current_site(request).domain,
                    'uid': urlsafe_base64_encode(force_bytes(associated_user.pk)),
                    'token': account_activation_token.make_token(associated_user),
                    "protocol": 'https' if request.is_secure() else 'http'
                })
                email = EmailMessage(subject, message, to=[associated_user.email])
                if email.send():
                    messages.success(request,
                        """
                        <h2>Password reset sent</h2><hr>
                        <p>
                            We've emailed you instructions for setting your password, if an account exists with the email you entered. 
                            You should receive them shortly.<br>If you don't receive an email, please make sure you've entered the address 
                            you registered with, and check your spam folder.
                        </p>
                        """
                    )
                else:
                    messages.error(request, "Problem sending reset password email, <b>SERVER PROBLEM</b>")

            return redirect('login')

        for key, error in list(form.errors.items()):
            if key == 'captcha' and error[0] == 'This field is required.':
                messages.error(request, "You must pass the reCAPTCHA test")
                continue

    form = PasswordResetForm()
    return render(
        request=request, 
        template_name="bank/reset-password.html", 
        context={"form": form}
        )

def passwordResetConfirm(request, uidb64, token):
    User = get_user_model()
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except:
        user = None

    if user is not None and account_activation_token.check_token(user, token):
        if request.method == 'POST':
            form = SetPasswordForm(user, request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, "Your password has been set. You may go ahead and <b>log in </b> now.")
                return redirect('login')
            else:
                for error in list(form.errors.values()):
                    messages.error(request, error)

        form = SetPasswordForm(user)
        return render(request, 'bank/change-password.html', {'form': form})
    else:
        messages.error(request, "Link is expired")

    messages.error(request, 'Something went wrong, redirecting back to Homepage')
    return redirect("login")



import secrets


@login_required
def pin(request):

    if request.method == 'POST':

        entered_pin = request.POST.get('entered_pin', '')

        if not entered_pin.isdigit() or len(entered_pin) != 4:
            messages.error(request, 'Please enter your four-digit PIN.')
            return redirect('pin')

        try:
            saved_pin = str(request.user.pin.pin)
        except AttributeError:
            messages.error(request, 'PIN is not configured.')
            return redirect('pin')

        if secrets.compare_digest(entered_pin, saved_pin):
            return redirect('pay-successfully')

        messages.error(request, 'Incorrect PIN. Please try again.')
        return redirect('pin')

    return render(request, 'bank/pin.html')


import random
import logging
import calendar

from datetime import date, datetime, timedelta
from decimal import Decimal, InvalidOperation
from decimal import Decimal

from django.conf import settings
from django.db import models
from django.utils.crypto import get_random_string
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import render, redirect
from django.urls import reverse
from django.utils.crypto import get_random_string

from .models import (
    DemoTransaction,
    LocalBankTransfer,
    InternationalBankTransfer,
)

logger = logging.getLogger(__name__)


# --------------------------------------------------
# FICTIONAL BANK DATA: USA AND EUROPE
# --------------------------------------------------

BANKS_BY_COUNTRY = {
    'United States': [
        'Chase Bank',
        'Bank of America',
        'Wells Fargo',
        'Citibank',
        'US Bank',
    ],
    'United Kingdom': [
        'Barclays',
        'HSBC UK',
        'Lloyds Bank',
        'NatWest',
        'Santander UK',
    ],
    'Germany': [
        'Deutsche Bank',
        'Commerzbank',
        'DZ Bank',
    ],
    'France': [
        'BNP Paribas',
        'Crédit Agricole',
        'Société Générale',
    ],
    'Netherlands': [
        'ING Bank',
        'ABN AMRO',
        'Rabobank',
    ],
    'Switzerland': [
        'UBS',
        'PostFinance',
        'Raiffeisen Switzerland',
    ],
    'Spain': [
        'Banco Santander',
        'BBVA',
        'CaixaBank',
    ],
    'Italy': [
        'UniCredit',
        'Intesa Sanpaolo',
        'Banco BPM',
    ],
    'Ireland': [
        'AIB',
        'Bank of Ireland',
        'Permanent TSB',
    ],
    'Belgium': [
        'KBC Bank',
        'Belfius',
        'BNP Paribas Fortis',
    ],
    'Austria': [
        'Erste Bank',
        'Raiffeisen Bank',
        'Bank Austria',
    ],
    'Portugal': [
        'Banco BPI',
        'Novo Banco',
        'Caixa Geral de Depósitos',
    ],
    'Sweden': [
        'SEB',
        'Swedbank',
        'Handelsbanken',
    ],
    'Norway': [
        'DNB',
        'Nordea',
        'SpareBank 1',
    ],
    'Denmark': [
        'Danske Bank',
        'Nordea Denmark',
        'Jyske Bank',
    ],
}


# --------------------------------------------------
# DEMO TRANSACTION DATA
# --------------------------------------------------

NAMES = [
    'James Anderson',
    'Michael Johnson',
    'David Williams',
    'Robert Brown',
    'Daniel Miller',
    'John Wilson',
    'William Moore',
    'Christopher Taylor',
    'Joseph Thomas',
    'Matthew Jackson',
]

MERCHANTS = [
    ('Walmart', 'Shopping'),
    ('Amazon', 'Shopping'),
    ('Target', 'Shopping'),
    ('Costco', 'Shopping'),
    ('Tesco', 'Grocery'),
    ('Carrefour', 'Grocery'),
    ('Aldi', 'Grocery'),
    ('Lidl', 'Grocery'),
    ('Netflix', 'Subscription'),
    ('Spotify', 'Subscription'),
    ('Apple Services', 'Subscription'),
    ('Uber', 'Payment'),
    ('Airbnb', 'Payment'),
]

MONTHLY_BILLS = [
    'Electricity Bill',
    'Water Bill',
    'Internet Bill',
    'Mobile Phone Bill',
    'Rent Payment',
    'Insurance Payment',
    'Gas Bill',
    'Cable TV Subscription',
]


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def random_bank():
    country = random.choice(list(BANKS_BY_COUNTRY.keys()))
    bank = random.choice(BANKS_BY_COUNTRY[country])
    return country, bank


def random_demo_identifier():
    return 'DEMO-' + get_random_string(12).upper()


def random_amount(minimum, maximum):
    minimum_cents = int(minimum * 100)
    maximum_cents = int(maximum * 100)

    return (
        Decimal(random.randint(minimum_cents, maximum_cents))
        / Decimal('100')
    )


def random_transaction_date(start_date, end_date):
    days = (end_date - start_date).days

    return start_date + timedelta(
        days=random.randint(0, days)
    )


def random_transfer_type(country):
    if country == 'United States':
        return random.choice([
            'ACH Transfer',
            'Domestic Wire',
        ])

    if country in [
        'United Kingdom',
        'Switzerland',
        'Norway',
        'Denmark',
    ]:
        return 'International Wire'

    return random.choice([
        'SEPA Transfer',
        'International Wire',
    ])


def create_demo_transaction(
    user,
    name,
    amount,
    direction,
    category,
    transaction_date,
    merchant='',
    is_monthly=False,
):
    country, bank_name = random_bank()

    account_type = random.choice([
        'Checking',
        'Savings',
    ])

    transfer_type = random_transfer_type(country)

    charge = Decimal('0.00')

    return DemoTransaction.objects.create(
        user=user,

        name=name,
        bank_name=bank_name,
        bank_country=country,

        merchant=merchant,

        account_name=name,
        account_number=random_demo_identifier(),
        account_identifier=random_demo_identifier(),
        iban=random_demo_identifier(),

        account_type=account_type,
        transfer_type=transfer_type,
        routing_number=random_demo_identifier(),

        amount=amount,
        charge=charge,
        total_amount=amount + charge,

        direction=direction,
        category=category,
        status='Completed',

        transaction_date=transaction_date,

        is_monthly=is_monthly,
        is_demo=True,
    )


# --------------------------------------------------
# GENERATE BULK DEMO TRANSACTIONS
# --------------------------------------------------

@login_required
def generate_demo_transactions(request):

    if request.method != 'POST':
        return render(
            request,
            'bank/generate_demo_transactions.html'
        )

    try:
        count = int(request.POST.get('count', 20))

        minimum = Decimal(
            request.POST.get('minimum', '10')
        )

        maximum = Decimal(
            request.POST.get('maximum', '5000')
        )

        start_date = date.fromisoformat(
            request.POST.get(
                'start_date',
                (date.today() - timedelta(days=90)).isoformat()
            )
        )

        end_date = date.fromisoformat(
            request.POST.get(
                'end_date',
                date.today().isoformat()
            )
        )

        monthly_bills = (
            request.POST.get('monthly_bills') == 'on'
        )

        sort_order = request.POST.get(
            'sort_order',
            'newest'
        )

        # Validation
        if count < 1 or count > 500:
            raise ValueError(
                'Generate between 1 and 500 transactions.'
            )

        if minimum <= 0 or maximum < minimum:
            raise ValueError(
                'Please enter a valid amount range.'
            )

        if end_date < start_date:
            raise ValueError(
                'End date cannot be earlier than start date.'
            )

        created_count = 0

        with transaction.atomic():

            # Generate ordinary transactions
            for index in range(count):

                transaction_date = random_transaction_date(
                    start_date,
                    end_date
                )

                if random.choice([True, False]):
                    direction = 'Credit'
                    category = random.choice([
                        'Payroll',
                        'Refund',
                        'Payment',
                    ])
                    name = random.choice(NAMES)
                    merchant = ''
                else:
                    direction = 'Debit'
                    merchant, category = random.choice(MERCHANTS)
                    name = merchant

                amount = random_amount(
                    minimum,
                    maximum
                )

                create_demo_transaction(
                    user=request.user,
                    name=name,
                    amount=amount,
                    direction=direction,
                    category=category,
                    transaction_date=transaction_date,
                    merchant=merchant,
                )

                created_count += 1

            # Generate monthly bills
            if monthly_bills:

                current_year = start_date.year
                current_month = start_date.month

                while (
                    current_year,
                    current_month
                ) <= (
                    end_date.year,
                    end_date.month
                ):

                    days_in_month = calendar.monthrange(
                        current_year,
                        current_month
                    )[1]

                    bill_date = date(
                        current_year,
                        current_month,
                        random.randint(1, days_in_month)
                    )

                    if start_date <= bill_date <= end_date:

                        bill_name = random.choice(
                            MONTHLY_BILLS
                        )

                        amount = random_amount(
                            minimum,
                            maximum
                        )

                        create_demo_transaction(
                            user=request.user,
                            name=bill_name,
                            amount=amount,
                            direction='Debit',
                            category='Monthly Bill',
                            transaction_date=bill_date,
                            merchant=bill_name,
                            is_monthly=True,
                        )

                        created_count += 1

                    if current_month == 12:
                        current_month = 1
                        current_year += 1
                    else:
                        current_month += 1

        messages.success(
            request,
            f'{created_count} fictional demo transactions generated successfully.'
        )

        return redirect(
            f"{reverse('transaction-history')}?sort={sort_order}"
        )

    except (
        ValueError,
        InvalidOperation,
    ) as error:

        messages.error(
            request,
            str(error)
        )

        return redirect(
            'generate-demo-transactions'
        )

    except Exception:

        logger.exception(
            'Demo transaction generation failed'
        )

        messages.error(
            request,
            'Could not generate demo transactions. Check your model fields and server logs.'
        )

        return redirect(
            'generate-demo-transactions'
        )


# --------------------------------------------------
# MAIN TRANSACTION HISTORY
# --------------------------------------------------