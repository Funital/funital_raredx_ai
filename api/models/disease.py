from sqlalchemy import Column, String, BigInteger, ForeignKey
from sqlalchemy.orm import relationship
from api.db import Base

class DiseaseMaster(Base):
    __tablename__ = "disease_master"

    disease_id = Column(String, primary_key=True, index=True) # ORPHA ID
    disease_name = Column(String, nullable=False)
    disorder_type = Column(String, nullable=True)
    source = Column(String, nullable=True)
    version = Column(String, nullable=True)

    # Relationships
    synonyms = relationship("DiseaseSynonym", back_populates="disease")
    xrefs = relationship("DiseaseXref", back_populates="disease")
    hpo_mappings = relationship("DiseaseHpoMapping", back_populates="disease")
    gene_mappings = relationship("DiseaseGeneMapping", back_populates="disease")


class DiseaseSynonym(Base):
    __tablename__ = "disease_synonym"

    synonym_id = Column(BigInteger, primary_key=True, autoincrement=True)
    disease_id = Column(String, ForeignKey("disease_master.disease_id"), nullable=False)
    synonym = Column(String, nullable=False)
    synonym_type = Column(String, nullable=True)

    disease = relationship("DiseaseMaster", back_populates="synonyms")


class DiseaseXref(Base):
    __tablename__ = "disease_xref"

    xref_id = Column(BigInteger, primary_key=True, autoincrement=True)
    disease_id = Column(String, ForeignKey("disease_master.disease_id"), nullable=False)
    xref_source = Column(String, nullable=False) # OMIM, MONDO 등
    xref_id_value = Column(String, nullable=False)
    mapping_relation = Column(String, nullable=True)
    source = Column(String, nullable=True)

    disease = relationship("DiseaseMaster", back_populates="xrefs")