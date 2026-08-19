from django import forms

from .models import EstimateRequest

INPUT_CLASS = (
    "w-full rounded-lg border border-stone-300 px-3 py-2.5 text-sm "
    "outline-none focus:border-brand focus:ring-2 focus:ring-brand/20"
)


class EstimateRequestForm(forms.ModelForm):
    """Shared free-estimate form used on static marketing pages."""

    # Honeypot — leave empty. Not shown to real users (hidden in template).
    website = forms.CharField(
        required=False,
        label="",
        widget=forms.TextInput(
            attrs={
                "autocomplete": "off",
                "tabindex": "-1",
                "aria-hidden": "true",
                # Avoid autocomplete of real fields; innocuous name for bots.
                "name": "website",
            }
        ),
    )

    class Meta:
        model = EstimateRequest
        fields = ("name", "phone", "email", "service", "message")
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": INPUT_CLASS,
                    "placeholder": "Your name",
                }
            ),
            "phone": forms.TextInput(
                attrs={
                    "class": INPUT_CLASS,
                    "placeholder": "(205) 555-0000",
                    "type": "tel",
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "class": INPUT_CLASS,
                    "placeholder": "you@email.com",
                }
            ),
            "service": forms.Select(attrs={"class": INPUT_CLASS}),
            "message": forms.Textarea(
                attrs={
                    "class": INPUT_CLASS,
                    "rows": 3,
                    "placeholder": "Property city, approximate length, style ideas…",
                }
            ),
        }

    def __init__(self, *args, id_prefix="estimate", **kwargs):
        kwargs.setdefault("auto_id", f"id_{id_prefix}_%s")
        super().__init__(*args, **kwargs)
        self.fields["name"].required = True
        self.fields["phone"].required = True
        self.fields["email"].required = False
        self.fields["service"].required = False
        self.fields["message"].required = False
        self.fields["service"].choices = [
            ("", "Select a service…"),
            *EstimateRequest.ServiceChoice.choices,
        ]

    def is_honeypot_triggered(self) -> bool:
        """True if the hidden field was filled (likely a bot)."""
        return bool((self.cleaned_data or {}).get("website", "").strip())
