# 🚦 Sistema de Gestión Inteligente de Tráfico en Semáforos - Torres Rodelo Miguel Alejandro

## 📋 Tabla de Contenidos
- [Descripción del Proyecto](#descripción-del-proyecto)
- [Justificación Técnica](#justificación-técnica)
- [Arquitectura del Sistema](#arquitectura-del-sistema)
- [Tecnologías Utilizadas](#tecnologías-utilizadas)
- [Instalación y Configuración](#instalación-y-configuración)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Dashboard y Métricas](#dashboard-y-métricas)
- [Resultados y Beneficios](#resultados-y-beneficios)

---

## 🎯 Descripción del Proyecto

Sistema IoT para la gestión inteligente de tráfico vehicular que monitorea y optimiza el flujo en intersecciones urbanas mediante sensores, MQTT, Prometheus y Grafana.

**🔍 Problema a resolver:** 
- Semáforos con tiempos fijos ineificientes
- Congestión vehicular en horas pico
- Falta de datos en tiempo real para toma de decisiones
- Ineficiencia en gestión de tráfico urbano

**💡 Solución propuesta:**
Sistema de monitoreo y análisis en tiempo real que permite:
- Detección automática de congestión
- Ajuste dinámico de ciclos de semáforos
- Visualización centralizada del estado del tráfico
- Alertas proactivas basadas en métricas

---

## 🧠 Justificación Técnica

### **¿Por qué este stack tecnológico?**

| Componente | Justificación | Beneficio |
|------------|---------------|-----------|
| **MQTT** | Protocolo lightweight ideal para IoT | Bajo consumo de ancho de banda, comunicación bidireccional |
| **Prometheus** | Especializado en métricas time-series | Escalable, queries poderosas, ideal para monitoreo |
| **Grafana** | Leader en visualización de métricas | Dashboards interactivos, alertas, múltiples data sources |
| **EC2 AWS** | Infraestructura escalable y confiable | Alta disponibilidad, fácil despliegue, costos controlados |

### **Ventajas sobre soluciones tradicionales:**

1. **🔄 Tiempo Real:** Datos actualizados cada 15 segundos
2. **📈 Escalable:** Fácil adición de nuevas intersecciones
3. **💾 Persistencia:** Histórico de datos para análisis
4. **🚨 Alertas:** Detección temprana de problemas

---

## 🏗️ Arquitectura del Sistema


<img width="200" alt="image" src="https://github.com/user-attachments/assets/0f904caf-741d-4f2d-8219-8d681a4ae017" />


---
### **Video de ejecución**


https://www.loom.com/share/bd3c8bdbeff84677874378b2eaa8543d?sid=4c1df1c0-d2e8-46f3-9680-b65e58f7ae32
