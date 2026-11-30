from django.db import models
from django.core.exceptions         import ValidationError


# ────────────────────────────────────────────────────────────────────
# Grupo de despesa
# ────────────────────────────────────────────────────────────────────
class Grupo(models.Model):
    nomeGrupo = models.CharField(
        verbose_name = 'Grupo de Despesa',
        max_length   = 50,
        unique       = True, 
    )

    class Meta:
        verbose_name = 'Grupo de Despesa'
        verbose_name_plural = 'Grupos de Despesas'
        ordering = ['nomeGrupo']
        db_table = 'grupo'

    def clean(self):
        if self.nomeGrupo:
            nome_limpo = self.nomeGrupo.strip().title()

            existe = (
                Grupo.objects.filter(nomeGrupo__iexact = nome_limpo)
                .exclude(pk = self.pk)
                .exists()
            )

        if existe:
            raise ValidationError({
                'nomeGrupo': 'Já existe um grupo com esse nome.'
            })

    def save(self, *args, **kwargs):
        if self.nomeGrupo:
            self.nomeGrupo = self.nomeGrupo.strip().title()

        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.nomeGrupo}"