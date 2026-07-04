from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from api.db import Base


class DisorderMaster(Base):
    __tablename__ = "disorder_master"

    orpha_code = Column(String(20), primary_key=True)
    disease_name = Column(String(255), nullable=False)
    disorder_type = Column(String(100), nullable=True)
    disorder_group = Column(String(100), nullable=True)

    synonyms = relationship("DisorderSynonym", back_populates="disorder")
    external_references = relationship("DisorderExternalReference", back_populates="disorder")
    gene_mappings = relationship("OrphanetGeneMapping", back_populates="disorder")
    hpo_mappings = relationship("OrphanetClinicalSignsHpo", back_populates="disorder")


class DisorderSynonym(Base):
    __tablename__ = "disorder_synonym"

    synonym_id = Column(Integer, primary_key=True, autoincrement=True)
    orpha_code = Column(String(20), ForeignKey("disorder_master.orpha_code"), nullable=False)
    synonym_name = Column(String(255), nullable=False)

    disorder = relationship("DisorderMaster", back_populates="synonyms")


class DisorderExternalReference(Base):
    __tablename__ = "disorder_external_reference"

    external_reference_id = Column(Integer, primary_key=True, autoincrement=True)
    orpha_code = Column(String(20), ForeignKey("disorder_master.orpha_code"), nullable=False)
    source = Column(Integer, ForeignKey("external_database_type.db_id"), nullable=False)
    reference = Column(String(50), nullable=False)
    mapping_relation_id = Column(Integer, ForeignKey("mapping_relation_type.relation_type_id"), nullable=False)
    icd_relation = Column(String(200), nullable=True)
    validation_status = Column(String(50), nullable=True)
    ref_url = Column(String(255), nullable=True)
    ref_uri = Column(String(255), nullable=True)

    disorder = relationship("DisorderMaster", back_populates="external_references")
    db_type = relationship("ExternalDatabaseType")
    mapping_relation = relationship("MappingRelationType")
