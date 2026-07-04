from sqlalchemy import Column, Integer, String, Boolean, Text, ForeignKey
from sqlalchemy.orm import relationship
from api.db import Base


class HpoOntologyNode(Base):
    __tablename__ = "hpo_ontology_nodes"

    hpo_id = Column(String(15), primary_key=True)
    hpo_label = Column(String(255), nullable=False)
    definition = Column(Text, nullable=True)
    comment = Column(Text, nullable=True)
    is_obsolete = Column(Boolean, nullable=False, default=False)
    replaced_by_hpo_id = Column(String(15), ForeignKey("hpo_ontology_nodes.hpo_id"), nullable=True)

    alt_ids = relationship("HpoAlternativeId", back_populates="hpo_node")
    synonyms = relationship("HpoSynonym", back_populates="hpo_node")
    xrefs = relationship("HpoXref", back_populates="hpo_node")
    clinical_signs = relationship("OrphanetClinicalSignsHpo", back_populates="hpo_node")
    annotations = relationship("HpoAnnotationEvidence", back_populates="hpo_node")
    parent_edges = relationship(
        "HpoOntologyEdge",
        foreign_keys="[HpoOntologyEdge.parent_hpo_id]",
        back_populates="parent_node",
    )
    child_edges = relationship(
        "HpoOntologyEdge",
        foreign_keys="[HpoOntologyEdge.child_hpo_id]",
        back_populates="child_node",
    )


class HpoAlternativeId(Base):
    __tablename__ = "hpo_alternative_id"

    alt_id_pk = Column(Integer, primary_key=True, autoincrement=True)
    hpo_id = Column(String(15), ForeignKey("hpo_ontology_nodes.hpo_id"), nullable=False)
    alt_id_value = Column(String(15), nullable=False)

    hpo_node = relationship("HpoOntologyNode", back_populates="alt_ids")


class HpoSynonym(Base):
    __tablename__ = "hpo_synonym"

    synonym_id = Column(Integer, primary_key=True, autoincrement=True)
    hpo_id = Column(String(15), ForeignKey("hpo_ontology_nodes.hpo_id"), nullable=False)
    synonym_text = Column(String(255), nullable=False)
    synonym_type_id = Column(String(10), nullable=False)  # EXACT / RELATED (VARCHAR 직접저장)

    hpo_node = relationship("HpoOntologyNode", back_populates="synonyms")


class HpoXref(Base):
    __tablename__ = "hpo_xref"

    xref_id = Column(Integer, primary_key=True, autoincrement=True)
    hpo_id = Column(String(15), ForeignKey("hpo_ontology_nodes.hpo_id"), nullable=False)
    external_source = Column(Integer, ForeignKey("external_database_type.db_id"), nullable=False)
    external_id = Column(String(50), nullable=False)

    hpo_node = relationship("HpoOntologyNode", back_populates="xrefs")
    db_type = relationship("ExternalDatabaseType")


class HpoOntologyEdge(Base):
    __tablename__ = "hpo_ontology_edges"

    hpo_edge_id = Column(Integer, primary_key=True, autoincrement=True)
    parent_hpo_id = Column(String(15), ForeignKey("hpo_ontology_nodes.hpo_id"), nullable=False)
    child_hpo_id = Column(String(15), ForeignKey("hpo_ontology_nodes.hpo_id"), nullable=False)
    relationship_type_id = Column(Integer, ForeignKey("hpo_relationship_type.relationship_type_id"), nullable=False)

    parent_node = relationship(
        "HpoOntologyNode",
        foreign_keys="[HpoOntologyEdge.parent_hpo_id]",
        back_populates="parent_edges",
    )
    child_node = relationship(
        "HpoOntologyNode",
        foreign_keys="[HpoOntologyEdge.child_hpo_id]",
        back_populates="child_edges",
    )
    relationship_type = relationship("HpoRelationshipType")
