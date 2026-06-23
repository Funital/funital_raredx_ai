from sqlalchemy import Column, String, BigInteger, ForeignKey, Numeric
from sqlalchemy.orm import relationship
from api.db import Base

class DiseaseHpoMapping(Base):
    __tablename__ = "disease_hpo_mapping"

    disease_hpo_id = Column(BigInteger, primary_key=True, autoincrement=True)
    disease_id = Column(String, ForeignKey("disease_master.disease_id"), nullable=False)
    hpo_id = Column(String, ForeignKey("hpo_term.hpo_id"), nullable=False)
    frequency = Column(String, nullable=True)
    evidence = Column(String, nullable=True)
    source = Column(String, nullable=True)
    confidence_score = Column(Numeric(5, 2), nullable=True)

    # Relationships
    disease = relationship("DiseaseMaster", back_populates="hpo_mappings")
    hpo_term = relationship("HpoTerm", back_populates="disease_mappings")