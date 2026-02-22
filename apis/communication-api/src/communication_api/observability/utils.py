from datetime import UTC, datetime

from common_schemas.schemas.communication.v1.emails.alert_observability import AlertObservability
from common_schemas.schemas.communication.v1.emails.heartbeat_observability import HeartbeatObservability


def format_timestamp(timestamp: datetime) -> str:
  """
  Format the timestamp to a human-readable string with timezone abbreviation.
  Example: "Oct 19, 2024 10:00 PM EDT"
  """
  if timestamp.tzinfo is None:
    timestamp = timestamp.replace(tzinfo=UTC)
  else:
    timestamp = timestamp.astimezone(UTC)

  formatted_time = timestamp.strftime("%b %d, %Y %I:%M %p %Z")
  return formatted_time


def generate_heartbeat_html(heartbeat_details: HeartbeatObservability) -> str:
  formatted_time = format_timestamp(heartbeat_details.timestamp)
  html_content = f"""
    <html>
    <body style="font-family: Arial, sans-serif; color: #333;">
        <h2 style="color: #2F5496;">💓 Heartbeat Notification</h2>
        <p><strong>Service Name:</strong> {heartbeat_details.service_name}</p>
        <p><strong>Status:</strong> {heartbeat_details.status}</p>
        <p><strong>Timestamp:</strong> {formatted_time}</p>
    </body>
    </html>
    """
  return html_content


def generate_alert_html(alert_details: AlertObservability) -> str:
  severity_color = {
    "Critical": "#D32F2F",
    "High": "#F57C00",
    "Medium": "#FFA000",
    "Low": "#388E3C",
    "Info": "#1976D2",
  }.get(alert_details.severity.value, "#333")

  formatted_time = format_timestamp(alert_details.timestamp)

  html_content = f"""
    <html>
    <body style="font-family: Arial, sans-serif; color: #333;">
        <h2 style="color: {severity_color};">🚨 Alert Notification</h2>
        <p><strong>Service Name:</strong> {alert_details.service_name}</p>
        <p><strong>Severity:</strong> {alert_details.severity}</p>
        <p><strong>Message:</strong> {alert_details.message}</p>
        <p><strong>Timestamp:</strong> {formatted_time}</p>
    """
  if alert_details.details:
    html_content += "<h2>Details:</h2><ul>"
    for key, value in alert_details.details.items():  # type: ignore
      html_content += f"<li><strong>{key}:</strong> {value}</li>"
    html_content += "</ul>"
  html_content += "</body></html>"
  return html_content
