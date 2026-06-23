from sqlalchemy import Column, String, Boolean, Text, BigInteger, ForeignKey
from sqlalchemy.orm import relationship
from api.db import Base

class HpoTerm(Base):
    __tablename__ = "hpo_term"

    hpo_id = Column(String, primary_key=True, index=True) # HP:XXXXXXX
    label = Column(String, nullable=False)
    definition = Column(Text, nullable=True)
    is_obsolete = Column(Boolean, default=False)
    alt_id = Column(String, nullable=True)
    source = Column(String, nullable=True)
    version = Column(String, nullable=True)

    # Relationships
    disease_mappings = relationship("DiseaseHpoMapping", back_populates="hpo_term")


class HpoOntologyEdge(Base):
    __tablename__ = "hpo_ontology_edge"

    edge_id = Column(BigInteger, primary_key=True, autoincrement=True)
    child_hpo_id = Column(String, ForeignKey("hpo_term.hpo_id"), nullable=False)
    parent_hpo_id = Column(String, ForeignKey("hpo_term.hpo_id"), nullable=False)
    relation = Column(String, default="is_a")
    source = Column(String, nullable=True)