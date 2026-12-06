import streamlit as st
from google import genai
from google.genai import types
import time

# ==========================================
# 1. CONFIGURAÇÃO DA PÁGINA E IDENTIDADE
# ==========================================
NOME_MENTORA = "[SEU NOME]"  # <--- Substitua pelo seu nome aqui!

st.set_page_config(
    page_title="AWS War Room: Escape Room CLF-C02",
    page_icon="🛡️",
    layout="wide"
)

# ==========================================
# 2. BANCO DE MISSÕES (3 SEMANAS DE REVISÃO)
# ==========================================
MISSOES = {
    "Missão 1: Arquitetura & Conceitos (Semana 1)": {
        1: {
            "titulo": "Sala 1: A Arquitetura Base (Computação & Rede)",
            "cenario": (
                "🚨 **ALERTA CRÍTICO:** O datacenter on-premises caiu durante a Black Friday! "
                "Você precisa levantar a infraestrutura mínima na AWS.\n\n"
                "Identifique o serviço ideal para cada componente abaixo e forme a **senha de 4 letras** "
                "com a **primeira letra** de cada serviço na ordem:\n"
                "1. Servidor virtual escalável para rodar a aplicação web.\n"
                "2. Armazenamento de objetos altamente durável para as fotos dos produtos.\n"
                "3. Banco de dados relacional gerenciado.\n"
                "4. Rede virtual isolada onde os recursos serão lançados."
            ),
            "dica_visual": "Formato da senha: 4 letras maiúsculas juntas (ex: ABCD).",
            "senha": "ESRV",
            "contexto_ia": "O aluno precisa identificar EC2 (servidor virtual), S3 (armazenamento de objetos), RDS (banco relacional) e VPC (rede isolada) para formar a sigla ESRV."
        },
        2: {
            "titulo": "Sala 2: O Cofre da Segurança (Shared Responsibility & IAM)",
            "cenario": (
                "🔒 **INTRUSÃO DETECTADA:** Um atacante está explorando falhas de configuração. "
                "Classifique cada item abaixo como responsabilidade da **AWS (A)** ou do **Cliente (C)** "
                "no Modelo de Responsabilidade Compartilhada:\n\n"
                "1. Atualização de patches do sistema operacional convidado (Guest OS) de uma instância EC2.\n"
                "2. Segurança física e controle de acesso biométrico aos data centers.\n"
                "3. Criptografia e gerenciamento de permissões dos arquivos no bucket S3.\n"
                "4. Manutenção do hardware e do hypervisor subjacente.\n\n"
                "**Bônus:** Qual mecanismo de autenticação deve ser ativado imediatamente na conta Root? (Sigla de 3 letras)"
            ),
            "dica_visual": "Formato da senha: 4 letras + hífen + 3 letras (ex: AAAA-XXX).",
            "senha": "CACA-MFA",
            "contexto_ia": "Modelo de Responsabilidade Compartilhada: Cliente cuida do que está NA nuvem (OS do EC2 = C, dados no S3 = C); AWS cuida DA nuvem (físico = A, hypervisor = A). Conta Root exige MFA."
        },
        3: {
            "titulo": "Sala 3: Labirinto da Alta Disponibilidade (Infraestrutura Global)",
            "cenario": (
                "🌍 **LATÊNCIA ALTA:** Usuários na América do Sul e Europa estão sofrendo lentidão. "
                "Decifre o código numérico de **4 dígitos** baseado na Infraestrutura Global da AWS:\n\n"
                "1. Quantas **Zonas de Disponibilidade (AZs)** no mínimo uma Região AWS possui?\n"
                "2. Quantas letras tem o nome do serviço de CDN da AWS que usa **Edge Locations** para cache?\n"
                "3. Quantas letras tem a sigla do firewall de aplicação web da AWS que protege contra SQL Injection e XSS?"
            ),
            "dica_visual": "Formato da senha: 4 números juntos (ex: 1234).",
            "senha": "3103",
            "contexto_ia": "1) Mínimo de 3 AZs por Região; 2) CloudFront tem 10 letras; 3) WAF tem 3 letras. Senha final: 3103."
        },
        4: {
            "titulo": "Sala 4: O Alerta de Faturamento (Billing & FinOps)",
            "cenario": (
                "💸 **ALERTA DO CFO:** A infraestrutura está de pé, mas os custos estão subindo! "
                "Some os valores correspondentes às melhores escolhas para reduzir custos:\n\n"
                "**Tabela de Valores:**\n"
                "* On-Demand = `10` | Spot Instances = `25` | Reserved Instances (3 anos) = `40`\n\n"
                "**Cenários:**\n"
                "1. Job de processamento de imagens em lote que pode ser interrompido e retomado sem impacto.\n"
                "2. Banco de dados crítico de produção que rodará 24/7 pelos próximos 3 anos.\n"
                "3. Some também o número de letras da sigla que representa o *Custo Total de Propriedade* (usado para comparar on-premises vs nuvem)."
            ),
            "dica_visual": "Formato da senha: Apenas o número da soma final (ex: 99).",
            "senha": "68",
            "contexto_ia": "Carga 1 usa Spot Instances (25); Carga 2 usa Reserved Instances 3 anos (40); Sigla TCO (Total Cost of Ownership) tem 3 letras. Soma: 25 + 40 + 3 = 68."
        }
    },

    "Missão 2: Segurança & IAM (Semana 2)": {
        1: {
            "titulo": "Sala 1: O Princípio do Privilégio Mínimo (IAM)",
            "cenario": (
                "🛡️ **AUDITORIA DE IDENTIDADE:** Novos estagiários e aplicações precisam de acesso à AWS, "
                "mas você deve aplicar o princípio do *Least Privilege*.\n\n"
                "Identifique o recurso correto do **AWS IAM** para cada caso e forme a senha com a **primeira letra** de cada resposta:\n"
                "1. Documento JSON que define explicitamente o que é permitido ou negado.\n"
                "2. Entidade temporária assumida por uma instância EC2 para acessar o S3 sem chaves fixas.\n"
                "3. Coleção de usuários que facilita atribuir permissões por departamento.\n"
                "4. Identidade individual criada para uma pessoa física acessar o console."
            ),
            "dica_visual": "Formato da senha: 4 letras maiúsculas juntas (ex: ABCD).",
            "senha": "PRGU",
            "contexto_ia": "Os recursos do IAM são: Policy (documento JSON), Role (identidade temporária para serviços), Group (conjunto de usuários) e User (pessoa física). Iniciais: PRGU."
        },
        2: {
            "titulo": "Sala 2: Escudo Perimetral & Detecção de Ameaças",
            "cenario": (
                "🚨 **ATAQUE DETECTADO:** O SOC (Centro de Operações de Segurança) identificou tráfego suspeito.\n\n"
                "Associe cada serviço de segurança da AWS à sua função principal e monte o código numérico:\n"
                "* **AWS GuardDuty** = `15` | **AWS Inspector** = `20` | **AWS Shield** = `30` | **AWS Macie** = `45`\n\n"
                "**Cenários:**\n"
                "1. Serviço que usa Machine Learning para descobrir e proteger dados sensíveis (PII/CPF) dentro de buckets S3.\n"
                "2. Serviço inteligente de detecção de ameaças que monitora logs (CloudTrail, VPC Flow Logs) continuamente.\n"
                "3. Serviço automatizado de gerenciamento de vulnerabilidades em instâncias EC2 e imagens de contêiner."
            ),
            "dica_visual": "Formato da senha: A soma dos 3 valores correspondentes (ex: 99).",
            "senha": "80",
            "contexto_ia": "Macie protege dados sensíveis no S3 (45); GuardDuty detecta ameaças via logs (15); Inspector avalia vulnerabilidades em EC2/ECR (20). Soma: 45 + 15 + 20 = 80."
        },
        3: {
            "titulo": "Sala 3: Criptografia & Auditoria",
            "cenario": (
                "🔐 **COMPLIANCE EXIGIDO:** Os auditores exigem rastreabilidade total e criptografia.\n\n"
                "Descubra as siglas/nomes dos serviços e forme a senha:\n"
                "1. Serviço que gerencia chaves criptográficas usadas para criptografar dados em repouso (sigla de 3 letras).\n"
                "2. Serviço que registra **quem fez o quê e quando** na conta AWS via chamadas de API (escreva apenas a palavra que vem depois de 'Cloud': Cloud______).\n"
                "3. Serviço que avalia continuamente a **conformidade das configurações** dos recursos ao longo do tempo (escreva apenas a palavra que vem depois de 'AWS': AWS ______)."
            ),
            "dica_visual": "Formato da senha: SIGLA-PALAVRA1-PALAVRA2 tudo em maiúsculo (ex: ABC-WATCH-DEPLOY).",
            "senha": "KMS-TRAIL-CONFIG",
            "contexto_ia": "1) KMS (Key Management Service); 2) CloudTrail audita chamadas de API; 3) AWS Config audita histórico de configuração de recursos. Senha: KMS-TRAIL-CONFIG."
        },
        4: {
            "titulo": "Sala 4: Defesa em Camadas na Rede (VPC Security)",
            "cenario": (
                "🧱 **BLOQUEIO DE REDE:** Você precisa diferenciar os dois firewalls virtuais da Amazon VPC.\n\n"
                "Responda com **SG** (Security Group) ou **NACL** (Network ACL) para cada afirmação:\n"
                "1. Opera no nível da **instância** (EC2).\n"
                "2. É **Stateless** (o tráfego de retorno precisa ser explicitamente liberado).\n"
                "3. Suporta apenas regras de **Allow** (permissão), nunca *Deny* explícito.\n"
                "4. Opera no nível da **Sub-rede** (Subnet)."
            ),
            "dica_visual": "Formato da senha: As 4 respostas separadas por hífen (ex: SG-SG-NACL-NACL).",
            "senha": "SG-NACL-SG-NACL",
            "contexto_ia": "Security Group (SG) atua na instância, é Stateful e só tem regras Allow. Network ACL (NACL) atua na Subnet, é Stateless e suporta Allow e Deny. Ordem: SG-NACL-SG-NACL."
        }
    },

    "Missão 3: FinOps & Revisão Final (Semana 3)": {
        1: {
            "titulo": "Sala 1: Planos de Suporte AWS (AWS Support Plans)",
            "cenario": (
                "📞 **INCIDENTE EM PRODUÇÃO:** O sistema caiu e você precisa acionar o suporte da AWS.\n\n"
