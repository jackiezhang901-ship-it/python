"""
Kafka client configuration and utilities
"""
from typing import Optional, List, Dict, Any, Callable
from kafka import KafkaProducer, KafkaConsumer
from kafka.errors import KafkaError
import json
import logging
from ..config.settings import get_settings

settings = get_settings()
logger = logging.getLogger(__name__)


class KafkaProducerClient:
    """Kafka producer wrapper"""

    _instance: Optional['KafkaProducerClient'] = None
    _producer: Optional[KafkaProducer] = None

    def __new__(cls):
        """Singleton pattern"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        """Initialize Kafka producer"""
        if self._producer is None:
            try:
                self._producer = KafkaProducer(
                    bootstrap_servers=settings.KAFKA_BOOTSTRAP_SERVERS,
                    value_serializer=lambda v: json.dumps(v).encode('utf-8'),
                    key_serializer=lambda k: k.encode('utf-8') if k else None,
                    acks='all',
                    retries=3,
                    max_in_flight_requests_per_connection=1,
                    enable_idempotence=True
                )
            except Exception as e:
                logger.error(f"Failed to initialize Kafka producer: {e}")
                raise

    @property
    def producer(self) -> KafkaProducer:
        """Get Kafka producer instance"""
        return self._producer

    def send(
        self,
        topic: str,
        value: Any,
        key: Optional[str] = None,
        partition: Optional[int] = None,
        timestamp_ms: Optional[int] = None
    ) -> bool:
        """
        Send message to Kafka topic

        Args:
            topic: Kafka topic name
            value: Message value (will be JSON serialized)
            key: Message key (optional)
            partition: Target partition (optional)
            timestamp_ms: Message timestamp (optional)

        Returns:
            True if sent successfully, False otherwise
        """
        try:
            future = self._producer.send(
                topic,
                value=value,
                key=key,
                partition=partition,
                timestamp_ms=timestamp_ms
            )
            # Block until message is sent
            record_metadata = future.get(timeout=10)
            logger.info(
                f"Message sent to topic {record_metadata.topic} "
                f"partition {record_metadata.partition} "
                f"offset {record_metadata.offset}"
            )
            return True
        except KafkaError as e:
            logger.error(f"Failed to send message to Kafka: {e}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error sending message to Kafka: {e}")
            return False

    def send_batch(
        self,
        topic: str,
        messages: List[Dict[str, Any]],
        key: Optional[str] = None
    ) -> int:
        """
        Send multiple messages to Kafka topic

        Args:
            topic: Kafka topic name
            messages: List of messages to send
            key: Optional key for all messages

        Returns:
            Number of messages sent successfully
        """
        success_count = 0
        for msg in messages:
            if self.send(topic, msg, key=key):
                success_count += 1
        return success_count

    def flush(self, timeout: Optional[float] = None):
        """Flush all pending messages"""
        if self._producer:
            self._producer.flush(timeout=timeout)

    def close(self):
        """Close Kafka producer"""
        if self._producer:
            self._producer.close()
            self._producer = None


class KafkaConsumerClient:
    """Kafka consumer wrapper"""

    def __init__(
        self,
        topics: List[str],
        group_id: str,
        auto_offset_reset: str = 'latest',
        enable_auto_commit: bool = True
    ):
        """
        Initialize Kafka consumer

        Args:
            topics: List of topics to subscribe to
            group_id: Consumer group ID
            auto_offset_reset: Where to start reading ('earliest' or 'latest')
            enable_auto_commit: Whether to auto-commit offsets
        """
        try:
            self._consumer = KafkaConsumer(
                *topics,
                bootstrap_servers=settings.KAFKA_BOOTSTRAP_SERVERS,
                group_id=group_id,
                auto_offset_reset=auto_offset_reset,
                enable_auto_commit=enable_auto_commit,
                value_deserializer=lambda m: json.loads(m.decode('utf-8')),
                key_deserializer=lambda k: k.decode('utf-8') if k else None,
                consumer_timeout_ms=1000
            )
        except Exception as e:
            logger.error(f"Failed to initialize Kafka consumer: {e}")
            raise

    @property
    def consumer(self) -> KafkaConsumer:
        """Get Kafka consumer instance"""
        return self._consumer

    def consume(self, callback: Callable[[Dict[str, Any]], None], max_messages: int = 100):
        """
        Consume messages from subscribed topics

        Args:
            callback: Function to call for each message
            max_messages: Maximum number of messages to consume
        """
        message_count = 0
        try:
            for message in self._consumer:
                if message_count >= max_messages:
                    break

                try:
                    callback({
                        'topic': message.topic,
                        'partition': message.partition,
                        'offset': message.offset,
                        'key': message.key,
                        'value': message.value,
                        'timestamp': message.timestamp
                    })
                    message_count += 1
                except Exception as e:
                    logger.error(f"Error processing message: {e}")
        except Exception as e:
            logger.error(f"Error consuming messages: {e}")

    def commit(self):
        """Commit current offsets"""
        if self._consumer:
            self._consumer.commit()

    def close(self):
        """Close Kafka consumer"""
        if self._consumer:
            self._consumer.close()
            self._consumer = None


# Global Kafka producer instance
kafka_producer = KafkaProducerClient()
