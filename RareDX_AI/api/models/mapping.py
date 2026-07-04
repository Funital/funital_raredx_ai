from sqlalchemy import Column, Integer, String, Boolean, Text, ForeignKey
from sqlalchemy.orm import relationship
from api.db import Base


class OrphanetGeneMapping(Base):
    __tablename__ = "orphanet_gene_mapping"

    gene_mapping_id = Column(Integer, primary_key=True, autoincrement=True)
    orpha_code = Column(String(20), ForeignKey("disorder_master.orpha_code"), nullable=False)
    gene_id = Column(Integer, ForeignKey("gene_master.gene_id"), nullable=False)
    association_type_id = Column(Integer, ForeignKey("association_type.association_type_id"), nullable=False)
    association_status = Column(String(20), nullable=False)  # Assessed / Not assessed (VARCHAR 직접저장)
    source_of_validation = Column(String(255), nullable=True)
    gene_synonyms = Column(Text, nullable=True)

    disorder = relationship("DisorderMaster", back_populates="gene_mappings")
    gene = relationship("GeneMaster", back_populates="gene_mappings")
    association_type = relationship("AssociationType")


class OrphanetClinicalSignsHpo(Base):
    __tablename__ = "orphanet_clinical_signs_hpo"

    clinical_signs_hpo_id = Column(Integer, primary_key=True, autoincrement=True)
    orpha_code = Column(String(20), ForeignKey("disorder_master.orpha_code"), nullable=False)
    hpo_id = Column(String(15), ForeignKey("hpo_ontology_nodes.hpo_id"), nullable=False)
    frequency_id = Column(Integer, ForeignKey("hpo_frequency_type.frequency_id"), nullable=False)
    frequency_text = Column(String(100), nullable=True)
    diagnostic_criteria = Column(Boolean, nullable=False, default=False)
    validation_status = Column(String(50), nullable=True)
    disorder_type = Column(String(50), nullable=True)   # denorm from disorder_master
    disorder_group = Column(String(100), nullable=True)  # denorm from disorder_master

    disorder = relationship("DisorderMaster", back_populates="hpo_mappings")
    hpo_node = relationship("HpoOntologyNode", back_populates="clinical_signs")
    frequency = relationship("HpoFrequencyType")


class HpoAnnotationEvidence(Base):
    __tablename__ = "hpo_annotation_evidence"

    annotation_id = Column(Integer, primary_key=True, autoincrement=True)
    disease_name = Column(String(255), nullable=False)   # denorm from disorder_master
    # ⚠ ORPHA/OMIM 혼재: OMIM ID는 disorder_master FK 무결성 미보장
    database_id = Column(String(20), ForeignKey("disorder_master.orpha_code"), nullable=False)
    hpo_id = Column(String(15), ForeignKey("hpo_ontology_nodes.hpo_id"), nullable=False)
    evidence_type_id = Column(Integer, ForeignKey("hpo_evidence_type.evidence_type_id"), nullable=False)
    frequency_id = Column(Integer, ForeignKey("hpo_frequency_type.frequency_id"), nullable=True)
    qualifier = Column(String(10), nullable=True)
    reference = Column(String(20), nullable=True)
    onset = Column(String(30), nullable=True)    # VARCHAR 직접저장
    sex = Column(String(10), nullable=True)      # VARCHAR 직접저장
    modifier = Column(String(30), nullable=True) # VARCHAR 직접저장
    aspect = Column(String(5), nullable=False)   # P / C / I / M (VARCHAR 직접저장)
    frequency_text = Column(String(100), nullable=True)
    biocuration = Column(String(100), nullable=True)

    hpo_node = relationship("HpoOntologyNode", back_populates="annotations")
    evidence_type = relationship("HpoEvidenceType")
    frequency = relationship("HpoFrequencyType")
