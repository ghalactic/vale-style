# Readability threshold

The configuration system reads each application's settings at startup and
applies them to the components that need them. When a setting changes, the
system validates the new value, stores it, and notifies the affected
components. Each component then sees a consistent view of the configuration
without a restart.
