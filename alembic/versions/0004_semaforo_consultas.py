"""semaforo de urgencia en consultas

Agrega consultas.semaforo (CHAR(1)): la urgencia que captura el médico, V (verde), A (amarillo) o R (rojo).
La columna admite NULL porque las consultas que ya existen no tienen semáforo; no se les inventa uno.

Revision ID: 0004
Revises: 0003
Create Date: 2026-11-30 12:00:00

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0004'
down_revision: Union[str, Sequence[str], None] = '0003'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('consultas', sa.Column('semaforo', sa.CHAR(length=1), nullable=True))
    op.create_check_constraint(
        'ck_consultas_semaforo', 'consultas', "semaforo IS NULL OR semaforo IN ('V', 'A', 'R')"
    )


def downgrade() -> None:
    op.drop_constraint('ck_consultas_semaforo', 'consultas', type_='check')
    op.drop_column('consultas', 'semaforo')
