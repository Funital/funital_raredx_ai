from sqlalchemy import Column, String, BigInteger, ForeignKey, Numeric
from sqlalchemy.orm import relationship
from api.db import Base

class GeneMaster(Base):
    __tablename__ = "gene_master"

    gene_id = Column(String, primary_key=True, index=True) # HGNC ID
    gene_symbol = Column(String, nullable=False, index=True)
    gene_name = Column(String, nullable=True)
    gene_type = Column(String, nullable=True)
    source = Column(String, nullable=True)
    version = Column(String, nullable=True)

    # Relationships
    disease_mappings = relationship("DiseaseGeneMapping", back_populates="gene")


class DiseaseGeneMapping(Base):
    __tablename__ = "disease_gene_mapping"

    disease_gene_id = Column(BigInteger, primary_key=True, autoincrement=True)
    disease_id = Column(String, ForeignKey("disease_master.disease_id"), nullable=False)
    gene_id = Column(String, ForeignKey("gene_master.gene_id"), nullable=False)
    association_type = Column(String, nullable=True)
    evidence = Column(String, nullable=True)
    source = Column(String, nullable=True)
    confidence_score = Column(Numeric(5, 2), nullable=True)

    # Relationships
    disease = relationship("DiseaseMaster", back_populates="gene_mappings")
    gene = relationship("GeneMaster", back_populates="disease_mappings")