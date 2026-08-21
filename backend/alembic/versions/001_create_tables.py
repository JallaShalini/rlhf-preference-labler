"""create_tables

Revision ID: 001
Revises: 
Create Date: 2026-08-18 14:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'prompt_pairs',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('prompt', sa.Text(), nullable=False),
        sa.Column('response_a', sa.Text(), nullable=False),
        sa.Column('response_b', sa.Text(), nullable=False),
        sa.Column('category', sa.String(length=255), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_prompt_pairs_category'), 'prompt_pairs', ['category'], unique=False)
    op.create_index(op.f('ix_prompt_pairs_id'), 'prompt_pairs', ['id'], unique=False)

    op.create_table(
        'annotations',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('pair_id', sa.Integer(), nullable=False),
        sa.Column('annotator_id', sa.String(length=255), nullable=False),
        sa.Column('chosen', sa.String(length=50), nullable=True),
        sa.Column('labeled_at', sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(['pair_id'], ['prompt_pairs.id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_annotations_annotator_id'), 'annotations', ['annotator_id'], unique=False)
    op.create_index(op.f('ix_annotations_chosen'), 'annotations', ['chosen'], unique=False)
    op.create_index(op.f('ix_annotations_id'), 'annotations', ['id'], unique=False)
    op.create_index(op.f('ix_annotations_pair_id'), 'annotations', ['pair_id'], unique=False)
    
    op.execute("""
    CREATE VIEW labels AS
    SELECT a.id, p.prompt, p.response_a, p.response_b, p.category, a.annotator_id, a.chosen
    FROM annotations a
    JOIN prompt_pairs p ON a.pair_id = p.id
    """)


def downgrade():
    op.drop_index(op.f('ix_annotations_pair_id'), table_name='annotations')
    op.drop_index(op.f('ix_annotations_id'), table_name='annotations')
    op.drop_index(op.f('ix_annotations_chosen'), table_name='annotations')
    op.drop_index(op.f('ix_annotations_annotator_id'), table_name='annotations')
    op.drop_table('annotations')
    
    op.drop_index(op.f('ix_prompt_pairs_id'), table_name='prompt_pairs')
    op.drop_index(op.f('ix_prompt_pairs_category'), table_name='prompt_pairs')
    op.drop_table('prompt_pairs')
