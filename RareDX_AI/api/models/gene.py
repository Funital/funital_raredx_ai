from sqlalchemy import Column, Integer, String, UniqueConstraint
from sqlalchemy.orm import relationship
from api.db import Base


class GeneMaster(Base):
    __tablename__ = "gene_master"

    gene_id = Column(Integer, primary_key=True)  # HGNC numeric ID
    gene_symbol = Column(String(20), nullable=False, unique=True)
    gene_name = Column(String(255), nullable=False)
    gene_type = Column(String(100), nullable=True)  # ⚠ lookup 테이블 미정의, VARCHAR 직접저장
    omim_id = Column(String(10), nullable=True)
    hgnc_id = Column(String(10), nullable=False)
    ensembl_id = Column(String(20), nullable=True)

    gene_mappings = relationship("OrphanetGeneMapping", back_populates="gene")
