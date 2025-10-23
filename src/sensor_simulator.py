import random
import time
import json
import paho.mqtt.client as mqtt
from datetime import datetime
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TrafficSensorSimulator:
    def __init__(self, intersection_id, mqtt_broker, mqtt_port=1883):
        self.intersection_id = intersection_id
        self.mqtt_broker = mqtt_broker
        self.mqtt_port = mqtt_port
        
        # Configurar cliente MQTT
        self.mqtt_client = mqtt.Client()
        self.mqtt_client.on_connect = self._on_mqtt_connect
        self.mqtt_client.on_disconnect = self._on_mqtt_disconnect
        
        # Estado inicial del semáforo
        self.signal_states = ['RED', 'YELLOW', 'GREEN']
        self.current_signal = 'RED'
        self.signal_change_time = time.time()
        
        # Patrones de tráfico por hora del día
        self.traffic_patterns = {
            'morning_rush': (7, 9, 0.8),    # 7-9 AM, alta densidad
            'day_time': (10, 16, 0.4),      # 10-16 PM, media densidad
            'evening_rush': (17, 19, 0.9),  # 17-19 PM, muy alta densidad
            'night': (20, 6, 0.1)           # 20-6 PM, baja densidad
        }
        
    def _on_mqtt_connect(self, client, userdata, flags, rc):
        if rc == 0:
            logger.info(f"✅ Conectado al broker MQTT en {self.mqtt_broker}:{self.mqtt_port}")
        else:
            logger.error(f"❌ Error de conexión MQTT: Código {rc}")
    
    def _on_mqtt_disconnect(self, client, userdata, rc):
        logger.warning("⚠️ Desconectado del broker MQTT")
    
    def connect_to_mqtt(self):
        """Conectar al broker MQTT"""
        try:
            self.mqtt_client.connect(self.mqtt_broker, self.mqtt_port, 60)
            self.mqtt_client.loop_start()
            return True
        except Exception as e:
            logger.error(f"❌ Error conectando a MQTT: {e}")
            return False
    
    def get_current_traffic_pattern(self):
        """Obtener patrón de tráfico basado en la hora actual"""
        current_hour = datetime.now().hour
        
        for pattern, (start_hour, end_hour, density) in self.traffic_patterns.items():
            if start_hour <= end_hour:
                if start_hour <= current_hour < end_hour:
                    return density
            else:  # Para patrones que cruzan medianoche
                if current_hour >= start_hour or current_hour < end_hour:
                    return density
        
        return 0.3  # Densidad por defecto
    
    def simulate_vehicle_count(self):
        """Simular conteo de vehículos por minuto"""
        base_density = self.get_current_traffic_pattern()
        
        # Vehículos por minuto (base + variación)
        base_vehicles = int(base_density * 60)  # 60 vehículos máximo en alta densidad
        variation = random.randint(-10, 10)
        
        return max(0, base_vehicles + variation)
    
    def simulate_wait_time(self, vehicle_count):
        """Simular tiempo de espera promedio basado en densidad"""
        base_wait = 30  # 30 segundos base
        
        if vehicle_count > 50:
            return random.randint(90, 180)  # 1.5-3 minutos en alta congestión
        elif vehicle_count > 30:
            return random.randint(60, 120)  # 1-2 minutos en media congestión
        else:
            return random.randint(20, 60)   # 20-60 segundos en flujo normal
    
    def simulate_traffic_density(self, vehicle_count):
        """Calcular densidad de tráfico (0-100%)"""
        max_capacity = 80  # Máxima capacidad de la intersección
        density = min(100, int((vehicle_count / max_capacity) * 100))
        return density
    
    def update_traffic_signal(self):
        """Actualizar estado del semáforo cada ciclo"""
        current_time = time.time()
        cycle_duration = 120  # 2 minutos por ciclo completo
        
        if current_time - self.signal_change_time > cycle_duration / 3:
            # Rotar entre estados: RED -> GREEN -> YELLOW -> RED
            if self.current_signal == 'RED':
                self.current_signal = 'GREEN'
            elif self.current_signal == 'GREEN':
                self.current_signal = 'YELLOW'
            else:
                self.current_signal = 'RED'
            
            self.signal_change_time = current_time
            logger.info(f"🔄 Semáforo cambió a: {self.current_signal}")
    
    def generate_sensor_data(self):
        """Generar paquete completo de datos del sensor"""
        # Actualizar estado del semáforo
        self.update_traffic_signal()
        
        # Generar datos
        vehicle_count = self.simulate_vehicle_count()
        wait_time = self.simulate_wait_time(vehicle_count)
        traffic_density = self.simulate_traffic_density(vehicle_count)
        
        sensor_data = {
            'timestamp': datetime.now().isoformat(),
            'intersection_id': self.intersection_id,
            'vehicle_count': vehicle_count,
            'wait_time_seconds': wait_time,
            'traffic_density_percent': traffic_density,
            'signal_state': self.current_signal,
            'cycle_efficiency': random.uniform(0.7, 0.95)  # Eficiencia del ciclo
        }
        
        return sensor_data
    
    def publish_sensor_data(self):
        """Publicar datos a los topics MQTT"""
        try:
            data = self.generate_sensor_data()
            
            # Publicar en topics específicos
            topics = {
                f'traffic/intersection/{self.intersection_id}/vehicle_count': data['vehicle_count'],
                f'traffic/intersection/{self.intersection_id}/wait_time': data['wait_time_seconds'],
                f'traffic/intersection/{self.intersection_id}/traffic_density': data['traffic_density_percent'],
                f'traffic/intersection/{self.intersection_id}/signal_status': data['signal_state'],
                f'traffic/intersection/{self.intersection_id}/all_data': json.dumps(data)
            }
            
            for topic, value in topics.items():
                if isinstance(value, (int, float)):
                    payload = str(value)
                else:
                    payload = value
                
                self.mqtt_client.publish(topic, payload)
                logger.info(f"📤 Publicado en {topic}: {payload}")
            
            return data
            
        except Exception as e:
            logger.error(f"❌ Error publicando datos: {e}")
            return None
    
    def run_simulation(self, duration_minutes=60, interval_seconds=10):
        """Ejecutar simulación continua"""
        logger.info(f"🚀 Iniciando simulación para intersección {self.intersection_id}")
        logger.info(f"⏱️  Duración: {duration_minutes} minutos, Intervalo: {interval_seconds} segundos")
        
        end_time = time.time() + (duration_minutes * 60)
        iteration = 0
        
        while time.time() < end_time:
            iteration += 1
            logger.info(f"🔁 Iteración {iteration}")
            
            data = self.publish_sensor_data()
            if data:
                logger.info(f"📊 Datos generados: {data['vehicle_count']} vehículos, "
                           f"espera: {data['wait_time_seconds']}s, "
                           f"densidad: {data['traffic_density_percent']}%")
            
            time.sleep(interval_seconds)
        
        logger.info("✅ Simulación completada")

# Función principal para ejecutar el simulador
def main():
    # Configuración - REEMPLAZA con la IP de tu EC2
    EC2_IP = "100.77.147.48"  # Tu IP del EC2
    INTERSECTION_ID = "001"
    
    # Crear y configurar simulador
    simulator = TrafficSensorSimulator(
        intersection_id=INTERSECTION_ID,
        mqtt_broker=EC2_IP
    )
    
    # Conectar a MQTT
    if simulator.connect_to_mqtt():
        # Esperar un poco para establecer conexión
        time.sleep(2)
        
        # Ejecutar simulación por 10 minutos (para pruebas)
        simulator.run_simulation(duration_minutes=10, interval_seconds=15)
        
        # Detener cliente MQTT
        simulator.mqtt_client.loop_stop()
        simulator.mqtt_client.disconnect()
    else:
        logger.error("❌ No se pudo conectar al broker MQTT")

if __name__ == "__main__":
    main()