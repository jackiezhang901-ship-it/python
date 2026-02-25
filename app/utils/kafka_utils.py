"""
Kafka utility functions for common operations
"""
from typing import Optional, List, Dict, Any, Callable
from ..core.kafka_client import kafka_producer, KafkaConsumerClient


class KafkaUtils:
    """Kafka utility functions"""

    @staticmethod
    def publish_event(
        topic: str,
        event_type: str,
        data: Dict[str, Any],
        key: Optional[str] = None
    ) -> bool:
        """
        Publish an event to Kafka

        Args:
            topic: Kafka topic name
            event_type: Type of event
            data: Event data
            key: Optional message key

        Returns:
            True if published successfully, False otherwise
        """
        message = {
            'event_type': event_type,
            'data': data
        }
        return kafka_producer.send(topic, message, key=key)

    @staticmethod
    def publish_user_event(
        event_type: str,
        user_id: int,
        data: Dict[str, Any]
    ) -> bool:
        """
        Publish a user-related event

        Args:
            event_type: Type of user event
            user_id: User ID
            data: Additional event data

        Returns:
            True if published successfully, False otherwise
        """
        message = {
            'event_type': event_type,
            'user_id': user_id,
            'data': data
        }
        return kafka_producer.send('user_events', message, key=str(user_id))

    @staticmethod
    def create_consumer(
        topics: List[str],
        group_id: str,
        auto_offset_reset: str = 'latest',
        enable_auto_commit: bool = True
    ) -> KafkaConsumerClient:
        """
        Create a new Kafka consumer

        Args:
            topics: List of topics to subscribe to
            group_id: Consumer group ID
            auto_offset_reset: Where to start reading
            enable_auto_commit: Whether to auto-commit offsets

        Returns:
            KafkaConsumerClient instance
        """
        return KafkaConsumerClient(
            topics=topics,
            group_id=group_id,
            auto_offset_reset=auto_offset_reset,
            enable_auto_commit=enable_auto_commit
        )

    @staticmethod
    def consume_events(
        topics: List[str],
        group_id: str,
        callback: Callable[[Dict[str, Any]], None],
        max_messages: int = 100,
        auto_offset_reset: str = 'latest'
    ):
        """
        Consume events from Kafka topics

        Args:
            topics: List of topics to consume from
            group_id: Consumer group ID
            callback: Function to call for each message
            max_messages: Maximum number of messages to consume
            auto_offset_reset: Where to start reading
        """
        consumer = KafkaUtils.create_consumer(
            topics=topics,
            group_id=group_id,
            auto_offset_reset=auto_offset_reset
        )

        try:
            consumer.consume(callback, max_messages)
        finally:
            consumer.close()

    @staticmethod
    def send_to_dead_letter_queue(
        original_topic: str,
        original_message: Dict[str, Any],
        error: str,
        key: Optional[str] = None
    ) -> bool:
        """
        Send failed message to dead letter queue

        Args:
            original_topic: Original topic the message was sent to
            original_message: Original message content
            error: Error message
            key: Optional message key

        Returns:
            True if sent successfully, False otherwise
        """
        dlq_message = {
            'original_topic': original_topic,
            'original_message': original_message,
            'error': error,
            'timestamp': original_message.get('timestamp')
        }
        return kafka_producer.send('dead_letter_queue', dlq_message, key=key)

    @staticmethod
    def publish_batch_events(
        topic: str,
        events: List[Dict[str, Any]],
        key: Optional[str] = None
    ) -> int:
        """
        Publish multiple events to Kafka

        Args:
            topic: Kafka topic name
            events: List of events to publish
            key: Optional key for all messages

        Returns:
            Number of events published successfully
        """
        return kafka_producer.send_batch(topic, events, key=key)
