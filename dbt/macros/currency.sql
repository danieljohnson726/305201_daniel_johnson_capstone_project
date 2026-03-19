{% macro convert_to_inr(amount) %}
    ({{ amount }} * 93.30)
{% endmacro %}