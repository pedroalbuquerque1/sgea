from django import forms
from .models import Event

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ["type", "titulo", "dt_inicio", "dt_fim", "local", "capacidade", "descricao"]
        widgets = {
            "dt_inicio": forms.DateTimeInput(attrs={"type": "datetime-local"}),
            "dt_fim": forms.DateTimeInput(attrs={"type": "datetime-local"}),
            "descricao": forms.Textarea(attrs={"rows": 4}),
        }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["titulo"].widget.attrs.update({"placeholder": "Ex.: Semana Acadêmica de TI"})
        self.fields["local"].widget.attrs.update({"placeholder": "Auditório Principal / Online"})

    def clean(self):
        cleaned = super().clean()
        dt_inicio = cleaned.get("dt_inicio")
        dt_fim = cleaned.get("dt_fim")
        capacidade = cleaned.get("capacidade")

        if dt_inicio and dt_fim and dt_fim <= dt_inicio:
            self.add_error("dt_fim", "A data de término deve ser posterior à data de início.")
        if capacidade is not None and capacidade < 0:
            self.add_error("capacidade", "Capacidade não pode ser negativa.")
        return cleaned
