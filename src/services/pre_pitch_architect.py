
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ARQV30 Enhanced v2.0 - Pre-Pitch Architect
Arquiteto de pré-pitch invisível
"""

import logging
import json
from typing import Dict, List, Any, Optional
from .ai_manager import QuantumAIManager
from .auto_save_manager import AutoSaveManager

logger = logging.getLogger(__name__)

class PrePitchArchitect:
    """Arquiteto de Pré-Pitch Invisível"""
    
    def __init__(self):
        """Inicializa o arquiteto de pré-pitch"""
        self.ai_manager = ai_manager
        from .auto_save_manager import auto_save_manager
        self.auto_save = auto_save_manager
        
        # Drivers mentais disponíveis
        self.mental_drivers = [
            "urgencia", "escassez", "autoridade", "reciprocidade",
            "prova_social", "consistencia", "afinidade", "contraste"
        ]
        
        logger.info("Pre-Pitch Architect inicializado")

    def generate_pre_pitch_system(self, mental_drivers: List[Dict[str, Any]], product_data: Dict[str, Any]) -> Dict[str, Any]:
        """Gera sistema de pré-pitch invisível"""
        
        try:
            logger.info(f"🎯 Gerando pré-pitch invisível com {len(mental_drivers)} drivers")
            
            # Salvar dados de entrada
            self.auto_save.salvar_etapa("pre_pitch_entrada", {
                "drivers": mental_drivers,
                "product_data": product_data
            }, categoria="pre_pitch")
            
            # Selecionar drivers mais eficazes
            selected_drivers = self._select_optimal_drivers(mental_drivers, product_data)
            
            # Salvar drivers selecionados
            self.auto_save.salvar_etapa("drivers_selecionados", selected_drivers, categoria="pre_pitch")
            
            # Criar orquestração emocional
            emotional_orchestration = self._create_emotional_orchestration(selected_drivers, product_data)
            
            # Salvar orquestração
            self.auto_save.salvar_etapa("orquestracao_emocional", emotional_orchestration, categoria="pre_pitch")
            
            # Gerar roteiro massivo
            try:
                massive_script = self._generate_massive_script(selected_drivers, emotional_orchestration, product_data)
            except Exception as e:
                logger.error(f"❌ Erro ao gerar roteiro massivo: {e}")
                massive_script = self._create_basic_script(product_data)
            
            # Sistema completo
            pre_pitch_system = {
                "selected_drivers": selected_drivers,
                "emotional_orchestration": emotional_orchestration,
                "massive_script": massive_script,
                "timing_strategy": self._create_timing_strategy(selected_drivers),
                "personalization_matrix": self._create_personalization_matrix(product_data)
            }
            
            logger.info("✅ Sistema de pré-pitch gerado com sucesso")
            return pre_pitch_system
            
        except Exception as e:
            logger.error(f"❌ Erro ao gerar pré-pitch: {e}")
            self.auto_save.salvar_etapa("ERRO_pre_pitch_sistema", {"error": str(e)}, status="erro", categoria="erros")
            
            # Retornar sistema básico
            logger.warning("🔄 Retornando pré-pitch básico")
            return self._create_basic_pre_pitch_system(product_data)

    def _select_optimal_drivers(self, drivers: List[Dict[str, Any]], product_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Seleciona os drivers mentais mais eficazes"""
        
        segment = product_data.get('segmento', 'Geral').lower()
        
        # Drivers específicos para médicos
        if 'medic' in segment:
            optimal_drivers = [
                {
                    "name": "autoridade",
                    "weight": 0.9,
                    "application": "Credenciais médicas e reconhecimento profissional",
                    "trigger_words": ["Dr.", "reconhecido", "especialista", "CFM"]
                },
                {
                    "name": "prova_social",
                    "weight": 0.8,
                    "application": "Depoimentos de outros médicos",
                    "trigger_words": ["colegas", "outros médicos", "comunidade médica"]
                },
                {
                    "name": "escassez",
                    "weight": 0.7,
                    "application": "Vagas limitadas para manter qualidade",
                    "trigger_words": ["exclusivo", "limitado", "selecionado"]
                },
                {
                    "name": "urgencia",
                    "weight": 0.6,
                    "application": "Mudanças rápidas na telemedicina",
                    "trigger_words": ["agora", "rapidamente", "não perca"]
                },
                {
                    "name": "reciprocidade",
                    "weight": 0.8,
                    "application": "Conteúdo gratuito e de valor",
                    "trigger_words": ["gratuito", "sem custo", "presente"]
                },
                {
                    "name": "consistencia",
                    "weight": 0.7,
                    "application": "Alinhamento com valores médicos",
                    "trigger_words": ["coerente", "alinhado", "profissional"]
                }
            ]
        else:
            # Drivers genéricos
            optimal_drivers = [
                {"name": "urgencia", "weight": 0.8, "application": "Criar senso de urgência"},
                {"name": "escassez", "weight": 0.7, "application": "Limitações da oferta"},
                {"name": "prova_social", "weight": 0.9, "application": "Depoimentos e casos"},
                {"name": "autoridade", "weight": 0.6, "application": "Credibilidade"},
                {"name": "reciprocidade", "weight": 0.7, "application": "Valor gratuito"},
                {"name": "consistencia", "weight": 0.5, "application": "Compromisso"}
            ]
        
        return optimal_drivers[:6]  # Máximo 6 drivers

    def _create_emotional_orchestration(self, drivers: List[Dict[str, Any]], product_data: Dict[str, Any]) -> Dict[str, Any]:
        """Cria orquestração emocional dos drivers"""
        
        return {
            "opening_phase": {
                "duration": "2-3 minutos",
                "primary_driver": "reciprocidade",
                "emotions": ["curiosidade", "interesse", "gratidão"],
                "techniques": [
                    "Compartilhar informação valiosa gratuita",
                    "Demonstrar expertise sem vender",
                    "Criar conexão genuína"
                ]
            },
            "development_phase": {
                "duration": "5-7 minutos", 
                "primary_driver": "autoridade",
                "emotions": ["confiança", "admiração", "segurança"],
                "techniques": [
                    "Mostrar credenciais e resultados",
                    "Apresentar casos de sucesso",
                    "Demonstrar conhecimento profundo"
                ]
            },
            "intensification_phase": {
                "duration": "3-5 minutos",
                "primary_driver": "prova_social",
                "emotions": ["pertencimento", "validação", "FOMO"],
                "techniques": [
                    "Depoimentos específicos",
                    "Histórias de transformação",
                    "Mostrar comunidade de sucesso"
                ]
            },
            "closing_phase": {
                "duration": "2-3 minutos",
                "primary_driver": "escassez",
                "emotions": ["urgência", "decisão", "ação"],
                "techniques": [
                    "Revelar limitações reais",
                    "Criar senso de exclusividade",
                    "Facilitar tomada de decisão"
                ]
            }
        }

    def _generate_massive_script(self, drivers: List[Dict[str, Any]], orchestration: Dict[str, Any], product_data: Dict[str, Any]) -> Dict[str, Any]:
        """Gera roteiro massivo usando IA"""
        
        prompt = f"""
        Crie um roteiro de pré-pitch invisível para:
        
        Segmento: {product_data.get('segmento', 'Geral')}
        Produto: {product_data.get('produto', 'Produto/Serviço')}
        Público: {product_data.get('publico', 'Profissionais')}
        
        Drivers mentais selecionados:
        {json.dumps([d['name'] for d in drivers], indent=2)}
        
        Orquestração emocional:
        {json.dumps(orchestration, indent=2)}
        
        O roteiro deve ter:
        1. Abertura (gancho + reciprocidade)
        2. Desenvolvimento (autoridade + prova social)
        3. Intensificação (escassez + urgência)
        4. Fechamento (chamada para ação)
        
        Cada seção deve conter:
        - Texto exato para falar
        - Momento de usar cada driver
        - Transições suaves
        - Gatilhos emocionais específicos
        
        Retorne em formato JSON estruturado.
        """
        
        try:
            response = self.ai_manager.generate_content(prompt, max_length=4000)
            
            # Tentar parsear JSON
            try:
                script_data = json.loads(response)
                
                # Validar estrutura mínima
                required_sections = ['abertura', 'desenvolvimento', 'intensificacao', 'fechamento']
                if not all(section in script_data for section in required_sections):
                    logger.error("❌ Seção obrigatória ausente no roteiro")
                    raise ValueError("Roteiro gerado é inválido")
                
                return script_data
                
            except json.JSONDecodeError:
                logger.warning("⚠️ IA retornou JSON inválido para roteiro massivo")
                raise ValueError("JSON inválido")
                
        except Exception as e:
            logger.error(f"❌ Erro ao gerar roteiro com IA: {e}")
            logger.warning("🔄 Usando roteiro básico")
            raise

    def _create_basic_script(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """Cria roteiro básico quando a IA falha"""
        
        segment = product_data.get('segmento', 'Geral')
        product = product_data.get('produto', 'este curso')
        
        if 'medic' in segment.lower():
            return {
                "abertura": {
                    "gancho": f"Dr., você sabia que médicos que dominam telemedicina ganham 40% mais?",
                    "reciprocidade": "Vou compartilhar gratuitamente os 3 segredos que descobri em 15 anos de prática",
                    "transicao": "Mas antes, deixe-me me apresentar..."
                },
                "desenvolvimento": {
                    "autoridade": "Sou especialista reconhecido pelo CFM em telemedicina",
                    "prova_social": "Já ajudei mais de 500 médicos a transformarem suas práticas",
                    "credibilidade": "Meus métodos são usados nos principais hospitais do país"
                },
                "intensificacao": {
                    "escassez": "Aceito apenas 50 médicos por turma para dar atenção individual",
                    "urgencia": "As vagas desta turma fecham em 48 horas",
                    "fomo": "A próxima turma só abre em 4 meses"
                },
                "fechamento": {
                    "chamada_acao": "Quer garantir sua vaga agora?",
                    "facilitacao": "É simples, clique no botão abaixo",
                    "reafirmacao": "Sua carreira médica nunca mais será a mesma"
                }
            }
        
        return {
            "abertura": {
                "gancho": f"Você sabia que {product} pode transformar sua vida profissional?",
                "reciprocidade": "Vou compartilhar gratuitamente informações valiosas",
                "transicao": "Mas primeiro, deixe-me me apresentar..."
            },
            "desenvolvimento": {
                "autoridade": "Sou especialista reconhecido na área",
                "prova_social": "Já ajudei centenas de profissionais",
                "credibilidade": "Meus métodos são comprovados"
            },
            "intensificacao": {
                "escassez": "Vagas limitadas disponíveis",
                "urgencia": "Oferta por tempo limitado",
                "fomo": "Não perca esta oportunidade"
            },
            "fechamento": {
                "chamada_acao": "Quer começar agora?",
                "facilitacao": "É simples e rápido",
                "reafirmacao": "Sua vida vai mudar"
            }
        }

    def _create_timing_strategy(self, drivers: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Cria estratégia de timing para os drivers"""
        
        return {
            "total_duration": "12-18 minutos",
            "phase_timing": {
                "abertura": "0-3 minutos",
                "desenvolvimento": "3-10 minutos", 
                "intensificacao": "10-15 minutos",
                "fechamento": "15-18 minutos"
            },
            "driver_activation": {
                "reciprocidade": "Primeiros 30 segundos",
                "autoridade": "Minutos 3-7",
                "prova_social": "Minutos 7-12",
                "escassez": "Minutos 12-15",
                "urgencia": "Últimos 3 minutos",
                "consistencia": "Durante todo o processo"
            },
            "transition_cues": [
                "Agora que você já entende...",
                "Deixe-me mostrar algo interessante...",
                "Aqui está o que realmente importa...",
                "E para finalizar..."
            ]
        }

    def _create_personalization_matrix(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """Cria matriz de personalização"""
        
        return {
            "segment_adaptations": {
                "medicos": {
                    "vocabulary": ["Dr.", "pacientes", "consultas", "diagnóstico"],
                    "pain_points": ["tempo", "regulamentação", "tecnologia"],
                    "aspirations": ["eficiência", "mais pacientes", "modernização"]
                },
                "executivos": {
                    "vocabulary": ["ROI", "resultados", "performance", "estratégia"],
                    "pain_points": ["competitividade", "inovação", "crescimento"],
                    "aspirations": ["liderança", "sucesso", "reconhecimento"]
                }
            },
            "communication_styles": {
                "analytical": "Dados, estatísticas, comparações",
                "relational": "Histórias, emoções, conexões",
                "practical": "Benefícios diretos, aplicação imediata",
                "innovative": "Novidades, tendências, futuro"
            }
        }

    def _create_basic_pre_pitch_system(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """Cria sistema de pré-pitch básico"""
        
        return {
            "selected_drivers": [
                {"name": "reciprocidade", "weight": 0.8},
                {"name": "autoridade", "weight": 0.7},
                {"name": "prova_social", "weight": 0.9},
                {"name": "escassez", "weight": 0.6}
            ],
            "emotional_orchestration": {
                "opening": "Gerar interesse e curiosidade",
                "middle": "Construir confiança e credibilidade", 
                "closing": "Criar urgência e ação"
            },
            "massive_script": self._create_basic_script(product_data),
            "timing_strategy": {
                "total_duration": "15 minutos",
                "phases": ["abertura", "desenvolvimento", "fechamento"]
            },
            "personalization_matrix": {
                "adaptations": "Baseadas no segmento do cliente"
            }
        }
