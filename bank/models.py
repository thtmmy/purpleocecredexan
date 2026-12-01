from django.db import models
from django.contrib.auth.models import User
from django.dispatch import receiver
from django.db.models.signals import pre_save, post_save
from django.db import models
from decimal import Decimal
import secrets
import random
from django.conf import settings
from django.db import models
from decimal import Decimal
from django.utils.crypto import get_random_string
from decimal import Decimal
from django.db import models
from django.contrib.auth.models import User
from django.utils.crypto import get_random_string
from django.utils.crypto import get_random_string



class DemoTransaction(models.Model):

    DIRECTIONS = [
        ('Credit', 'Credit'),
        ('Debit', 'Debit'),
    ]

    CATEGORIES = [
        ('Bank Transfer', 'Bank Transfer'),
        ('Grocery', 'Grocery'),
        ('Shopping', 'Shopping'),
        ('Monthly Bill', 'Monthly Bill'),
        ('Subscription', 'Subscription'),
        ('Payment', 'Payment'),
        ('Payroll', 'Payroll'),
        ('Refund', 'Refund'),
    ]

    STATUS_CHOICES = [
        ('Completed', 'Completed'),
        ('Pending', 'Pending'),
        ('Processing', 'Processing'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='demo_transactions'
    )

    # Transaction display name, such as Payroll or Walmart
    name = models.CharField(max_length=200)

    # Bank and account information
    bank_name = models.CharField(max_length=200, blank=True, default='')
    bank_country = models.CharField(max_length=60, blank=True, default='')
    account_name = models.CharField(max_length=200, blank=True, default='')
    account_number = models.CharField(max_length=40, blank=True, default='')
    account_type = models.CharField(max_length=30, blank=True, default='')
    transfer_type = models.CharField(max_length=40, blank=True, default='')
    routing_number = models.CharField(max_length=40, blank=True, default='')
    iban = models.CharField(max_length=40, blank=True, default='')
    account_name = models.CharField(
    max_length=200,
    blank=True,
    default=''
    )
    # Keep this field if your existing templates use it
    account_identifier = models.CharField(
        max_length=40,
        blank=True,
        default=''
    )

    merchant = models.CharField(max_length=200, blank=True, default='')

    amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=Decimal('0.00')
    )

    charge = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=Decimal('0.00')
    )

    total_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=Decimal('0.00')
    )

    direction = models.CharField(max_length=10, choices=DIRECTIONS)
    category = models.CharField(max_length=30, choices=CATEGORIES)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Completed'
    )

    # This is the date displayed in transaction history
    transaction_date = models.DateField()

    is_monthly = models.BooleanField(default=False)
    is_demo = models.BooleanField(default=True)

    reference = models.CharField(
        max_length=30,
        unique=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.reference:
            self.reference = 'DEMO-' + get_random_string(12).upper()

        # Keep total_amount consistent if it was not explicitly supplied
        if self.total_amount == Decimal('0.00'):
            self.total_amount = self.amount + self.charge

        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.name} - {self.reference}'
class LocalBankTransfer(models.Model):

    TRANSFER_TYPES = [
        ('ACH', 'ACH Transfer'),
        ('Wire', 'Domestic Wire Transfer'),
    ]

    ACCOUNT_TYPES = [
        ('Checking', 'Checking Account'),
        ('Savings', 'Savings Account'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Processing', 'Processing'),
        ('Completed', 'Completed'),
        ('Failed', 'Failed'),
        ('Cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='local_bank_transfers'
    )

    # Recipient information

    bank_name = models.CharField(max_length=200)

    account_name = models.CharField(max_length=200)

    routing_number = models.CharField(max_length=9)

    account_number = models.CharField(max_length=34)

    account_type = models.CharField(
        max_length=20,
        choices=ACCOUNT_TYPES,
        default='Checking'
    )

    # Transfer information
    transfer_type = models.CharField(
        max_length=20,
        choices=TRANSFER_TYPES,
        default='ACH'
    )

    amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=Decimal('0.00')
    )

    charge = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=Decimal('0.00')
    )

    currency = models.CharField(
        max_length=3,
        default='USD'
    )

    total_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=Decimal('0.00')
    )

    purpose = models.TextField(
        blank=True,
        null=True
    )

    reference = models.CharField(
        max_length=30,
        unique=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):

        if not self.reference:
            self.reference = (
                'LBT-' + get_random_string(12).upper()
            )

        self.total_amount = self.amount + self.charge

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.account_name} - {self.reference}"



from decimal import Decimal
from django.db import models
from django.contrib.auth.models import User
from django.utils.crypto import get_random_string


class InternationalBankTransfer(models.Model):

    TRANSFER_TYPES = [
        ('SWIFT', 'SWIFT Transfer'),
        ('Wire', 'International Wire Transfer'),
    ]

    ACCOUNT_TYPES = [
        ('Checking', 'Checking Account'),
        ('Savings', 'Savings Account'),
        ('Business', 'Business Account'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Processing', 'Processing'),
        ('Completed', 'Completed'),
        ('Failed', 'Failed'),
        ('Cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='international_bank_transfers'
    )

    # Recipient information

    recipient_country = models.CharField(max_length=100)

    bank_name = models.CharField(max_length=200)

    bank_address = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    account_name = models.CharField(max_length=200)

    account_number = models.CharField(max_length=34)

    iban = models.CharField(
        max_length=34,
        blank=True,
        null=True
    )

    swift_code = models.CharField(max_length=11)

    routing_number = models.CharField(
        max_length=34,
        blank=True,
        null=True
    )

    account_type = models.CharField(
        max_length=20,
        choices=ACCOUNT_TYPES,
        default='Checking'
    )

    # Intermediary bank information
    intermediary_bank_name = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    intermediary_swift_code = models.CharField(
        max_length=11,
        blank=True,
        null=True
    )

    # Transfer information
    transfer_type = models.CharField(
        max_length=20,
        choices=TRANSFER_TYPES,
        default='SWIFT'
    )

    amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=Decimal('0.00')
    )

    charge = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=Decimal('0.00')
    )

    currency = models.CharField(
        max_length=3,
        default='USD'
    )

    recipient_currency = models.CharField(
        max_length=3,
        default='USD'
    )

    exchange_rate = models.DecimalField(
        max_digits=18,
        decimal_places=6,
        default=Decimal('1.000000')
    )

    converted_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=Decimal('0.00')
    )

    total_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=Decimal('0.00')
    )
    bank_country = models.CharField(max_length=60, blank=True)
    purpose = models.TextField(
        blank=True,
        null=True
    )

    reference = models.CharField(
        max_length=30,
        unique=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):

        if not self.reference:
            self.reference = (
                'IBT-' + get_random_string(12).upper()
            )

        self.total_amount = self.amount + self.charge

        self.converted_amount = (
            self.amount * self.exchange_rate
        )

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.account_name} - {self.reference}"


class Profile (models.Model):
    user = models.OneToOneField (User, null = True, blank = True, on_delete = models.CASCADE)
    name = models.CharField (max_length = 200,  null = True)
    address = models.CharField (max_length = 200,  null = True)
    zip_code = models.CharField (max_length = 200, null = True)
    phone_number = models.CharField (max_length = 200, null = True)
    country = models.CharField (max_length = 200, null = True)
    gender = models.CharField (max_length = 200, null = True)
    date_of_birth = models.CharField (max_length = 200, null = True)
    home_address = models.CharField (max_length = 200, null = True)
    occupation = models.CharField (max_length = 200, null = True)
    annual_income_range = models.CharField (max_length = 200, null = True)
    pin = models.CharField (max_length = 200, null = True)
    profile_pic = models.ImageField (default = "avater.png", null = True, blank = True)


    def __str__(self):
        return str(self.name)


class Deposit (models.Model):
    user = models.OneToOneField (User, null = True, blank = True, on_delete = models.CASCADE)
    name = models.CharField (max_length = 200,  null = True)
    main_balance = models.CharField (max_length = 200,  null = True, default = "0",)
    main_income = models.CharField (max_length = 200, null = True, default = "0",)
    main_expense = models.CharField (max_length = 200, null = True, default = "0",)
    crypto_balance = models.CharField (max_length = 200, null = True, default = "0",)
    crypto_income = models.CharField (max_length = 200, null = True,default = "0",)
    crypto_expense = models.CharField (max_length = 200, null = True, default = "0",)
    currency = models.CharField (max_length = 200, null = True, default = "$",)

    def __str__(self):
        return str(self.name)

class Card (models.Model):
    user = models.OneToOneField (User, null = True, blank = True, on_delete = models.CASCADE)
    name = models.CharField (max_length = 200,  null = True)
    card_type = models.CharField (max_length = 200,  null = True, default = "0",)
    card_number = models.CharField (max_length = 200, null = True, default = "**** **** **** ****",)
    exp_date = models.CharField (max_length = 200, null = True, default = "12/29",)
    cvv = models.CharField (max_length = 200, null = True, default = "***",)

    def __str__(self):
        return str(self.name)

class Accountnumber(models.Model):
    user = models.OneToOneField(
        User,
        null=True,
        blank=True,
        on_delete=models.CASCADE
    )

    name = models.CharField(
        max_length=200,
        null=True,
        blank=True
    )

    account_number = models.CharField(
        max_length=10,
        unique=True,
        null=True,
        blank=True
    )

    def generate_account_number(self):
        while True:
            number = str(random.randint(1000000000, 9999999999))

            if not Accountnumber.objects.filter(
                account_number=number
            ).exists():
                return number

    def save(self, *args, **kwargs):
        if not self.account_number:
            self.account_number = self.generate_account_number()

        super().save(*args, **kwargs)

    def __str__(self):
        return str(self.name or self.user)

class Withdraw (models.Model):
    user = models.OneToOneField (User, null = True, blank = True, on_delete = models.CASCADE)
    name = models.CharField (max_length = 200,  null = True)
    bank = models.CharField (max_length = 200,  null = True, )
    account_number = models.CharField (max_length = 200,  null = True)
    amount = models.CharField (max_length = 200,  null = True)
    status = models.CharField (max_length = 200,  null = True, default = "Pending", )


    def __str__(self):
        return str(self.name)


class Pin (models.Model):
    user = models.OneToOneField (User, null = True, blank = True, on_delete = models.CASCADE)
    name = models.CharField (max_length = 200,  null = True)
    pin = models.CharField (max_length = 200, null = True, default = "0000")


    def __str__(self):
        return str(self.name)





import random
import calendar

from datetime import datetime, date
from decimal import Decimal

from django.utils.crypto import get_random_string

from .models import DemoTransaction


BANKS = [
    'Bank of America',
    'Wells Fargo',
    'Chase Bank',
    'Citibank',
    'U.S. Bank',
    'Capital One',
    'PNC Bank',
    'TD Bank',
    'Goldman Sachs',
    'Morgan Stanley',
    'Ally Bank',
    'Discover Bank',
    'Citizens Bank',
    'Truist Bank',
]

NAMES = [
    'James Anderson',
    'Michael Johnson',
    'William Smith',
    'David Williams',
    'Robert Brown',
    'Daniel Miller',
    'Christopher Davis',
    'Matthew Wilson',
    'Joseph Moore',
    'Andrew Taylor',
    'Emily Johnson',
    'Olivia Smith',
    'Sophia Williams',
    'Emma Brown',
    'Isabella Davis',
    'Charlotte Wilson',
    'Amelia Moore',
    'Mia Taylor',
]

MERCHANTS = [
    ('Walmart', 'Shopping'),
    ('7-Eleven', 'Shopping'),
    ('Kroger', 'Grocery'),
    ('Whole Foods Market', 'Grocery'),
    ('Target', 'Shopping'),
    ('Costco', 'Shopping'),
    ('Aldi', 'Grocery'),
    ('Trader Joe\'s', 'Grocery'),
    ('Safeway', 'Grocery'),
    ('Publix', 'Grocery'),
    ('Amazon', 'Shopping'),
    ('CVS Pharmacy', 'Shopping'),
]

MONTHLY_BILLS = [
    'Monthly Utility Bill',
    'Internet Service',
    'Mobile Phone Bill',
    'Streaming Subscription',
    'Insurance Payment',
    'Electricity Bill',
    'Water Bill',
    'Monthly Service Charge',
]


def random_amount(minimum, maximum):
    cents = random.randint(
        int(minimum * 100),
        int(maximum * 100)
    )
    return Decimal(cents) / Decimal('100')


def generate_demo_transaction(
    user,
    minimum,
    maximum,
    transaction_date,
    monthly=False
):
    direction = random.choice(['Credit', 'Debit'])

    if monthly:
        category = 'Monthly Bill'
        merchant = random.choice(MONTHLY_BILLS)
        direction = 'Debit'
        name = merchant

    elif direction == 'Credit':
        category = random.choice(['Payroll', 'Refund'])
        merchant = ''
        name = random.choice(NAMES)

    else:
        merchant, category = random.choice(MERCHANTS)
        name = merchant

    amount = random_amount(minimum, maximum)

    DemoTransaction.objects.create(
        user=user,
        name=name,
        bank_name=random.choice(BANKS),
        merchant=merchant,
        account_identifier=(
            'HON-ACCT-' + get_random_string(8).upper()
        ),
        iban='HMO-IBAN-' + get_random_string(8).upper(),
        amount=amount,
        charge=Decimal('0.00'),
        direction=direction,
        category=category,
        status='Completed',
        transaction_date=transaction_date,
        is_monthly=monthly,
        is_demo=True,
    )


