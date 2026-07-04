from sqlalchemy import Column, Integer, String, Numeric
from api.db import Base


class AssociationType(Base):
    __tablename__ = "association_type"

    association_type_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)


class HpoFrequencyType(Base):
    __tablename__ = "hpo_frequency_type"

    frequency_id = Column(Integer, primary_key=True, autoincrement=True)
    frequency_band = Column(String(30), nullable=False)
    percentage_range = Column(String(50), nullable=True)


class HpoEvidenceType(Base):
    __tablename__ = "hpo_evidence_type"

    evidence_type_id = Column(Integer, primary_key=True, autoincrement=True)
    evidence_name = Column(String(50), nullable=False)
    evidence_weight = Column(Numeric(5, 3), nullable=False)


class HpoRelationshipType(Base):
    __tablename__ = "hpo_relationship_type"

    relationship_type_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), nullable=False)


class ExternalDatabaseType(Base):
    __tablename__ = "external_database_type"

    db_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), nullable=False)
    url = Column(String(255), nullable=True)


class MappingRelationType(Base):
    __tablename__ = "mapping_relation_type"

    relation_type_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), nullable=False)
