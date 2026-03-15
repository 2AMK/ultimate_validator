"""
Esquema de regras para validação de dados de entrada. Define as regras e os tipos de dados esperados para cada campo, garantindo que os dados sejam consistentes e válidos antes de serem processados pela aplicação.
"""

from pydantic import BaseModel, Field
from typing import Optional

class RuleSchema(BaseModel):
    """
    Esquema de regra para validação de dados de entrada.
    """
    name: str = Field(..., description="Nome da regra")
    description: Optional[str] = Field(None, description="Descrição da regra")
    