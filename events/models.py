# events/models.py
from django.conf import settings
from django.db import models
from django.utils import timezone


class EventType(models.TextChoices):
    SEMINAR = "seminar", "Seminário"
    TALK = "talk", "Palestra"
    WORKSHOP = "workshop", "Minicurso"
    WEEK = "week", "Semana Acadêmica"


class Event(models.Model):
    type = models.CharField("Tipo", max_length=20, choices=EventType.choices)
    titulo = models.CharField("Título", max_length=255)
    dt_inicio = models.DateTimeField("Data de Início")
    dt_fim = models.DateTimeField("Data de Término")
    local = models.CharField("Local", max_length=255)
    capacidade = models.PositiveIntegerField("Capacidade", default=0)
    admin = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="events_administered",
        verbose_name="Administrador",
    )
    descricao = models.TextField("Descrição", blank=True)

    finalizado_em = models.DateTimeField(
        "Finalizado manualmente em",
        null=True,
        blank=True,
    )

    def __str__(self):
        return f"{self.titulo} ({self.get_type_display()})"

    @property
    def slots_left(self):
        if not self.capacidade:
            return None
        return max(self.capacidade - self.registrations.count(), 0)

    @property
    def is_finished(self):

        if self.finalizado_em:
            return True
        if self.dt_fim and self.dt_fim <= timezone.now():
            return True
        return False


class Registration(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="registrations",
    )
    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="registrations",
    )
    registered_at = models.DateTimeField("Registrado em", auto_now_add=True)

    class Meta:
        unique_together = ("user", "event")

    def __str__(self):
        return f"{self.user} - {self.event} ({self.registered_at:%Y-%m-%d %H:%M})"
