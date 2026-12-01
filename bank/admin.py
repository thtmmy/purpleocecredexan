from django.contrib import admin
from .models import *
from django.contrib import admin

from django.contrib import admin
from .models import LocalBankTransfer
from .models import InternationalBankTransfer


@admin.register(InternationalBankTransfer)
class InternationalBankTransferAdmin(admin.ModelAdmin):

    list_display = (
        'reference',
        'user',
        'account_name',
        'recipient_country',
        'bank_name',
        'amount',
        'currency',
        'converted_amount',
        'recipient_currency',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'transfer_type',
        'account_type',
        'currency',
        'recipient_currency',
        'recipient_country',
        'created_at',
    )

    search_fields = (
        'reference',
        'account_name',
        'account_number',
        'iban',
        'swift_code',
        'bank_name',
        'user__username',
        'user__email',
    )

    readonly_fields = (
        'reference',
        'total_amount',
        'converted_amount',
        'created_at',
        'updated_at',
    )

    ordering = ('-created_at',)
    list_per_page = 25

    fieldsets = (
        ('User Information', {
            'fields': ('user',)
        }),

        ('Bank Information', {
            'fields': (
                'account_name',
                'recipient_country',
                'bank_name',
                'bank_address',
                'account_number',
                'iban',
                'swift_code',
                'routing_number',
                'account_type',
            )
        }),

        ('Intermediary Bank Information', {
            'fields': (
                'intermediary_bank_name',
                'intermediary_swift_code',
            ),
            'classes': ('collapse',),
        }),

        ('Transfer Information', {
            'fields': (
                'transfer_type',
                'amount',
                'charge',
                'currency',
                'recipient_currency',
                'exchange_rate',
                'converted_amount',
                'total_amount',
                'purpose',
            )
        }),

        ('Transaction Status', {
            'fields': (
                'reference',
                'status',
            )
        }),

        ('Date Information', {
            'fields': (
                'created_at',
                'updated_at',
            ),
            'classes': ('collapse',),
        }),
    )

@admin.register(LocalBankTransfer)
class LocalBankTransferAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'bank_name',
        'account_name',
        'amount',
        'charge',
        'total_amount',
        'transfer_type',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'transfer_type',
        'account_type',
        'created_at',
    )

    search_fields = (
        'bank_name',
        'account_name',
        'reference',
    )

    readonly_fields = (
        'reference',
        'total_amount',
        'created_at',
        'updated_at',
    )

    ordering = ('-created_at',)

admin.site.register (Profile)
admin.site.register (Deposit)
admin.site.register (Card)
admin.site.register (Accountnumber)
admin.site.register (Withdraw)
admin.site.register (Pin)

from django.contrib import admin
from .models import DemoTransaction


@admin.register(DemoTransaction)
class DemoTransactionAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'account_name',
        'bank_name',
        'bank_country',
        'amount',
        'direction',
        'category',
        'status',
        'transaction_date',
        'is_demo',
    )

    list_filter = (
        'bank_country',
        'bank_name',
        'direction',
        'category',
        'status',
        'is_demo',
        'transaction_date',
    )

    search_fields = (
        'name',
        'account_name',
        'bank_name',
        'account_number',
        'reference',
    )

    readonly_fields = (
        'reference',
        'created_at',
    )

    ordering = ('-transaction_date',)

    list_per_page = 50
