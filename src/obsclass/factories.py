# we need a method/function here that allows me to instantiate a new observable_property
# while referring to a pre-existing observable property subclass
# and copy any of its arguments that is not specified for the new observable_property_instance

from typing import Optional, Dict, Any
from obsclass.peh import ObservableProperty, ObservablePropertySubClass


def instantiate_observable_property(
    subclass: ObservablePropertySubClass,
    *,
    id: str,
    name: Optional[str] = None,
    description: Optional[str] = None,
    unit: Optional[str] = None,
    extra: Optional[Dict[str, Any]] = None,
) -> ObservableProperty:
    """
    Create a new ObservableProperty instance that:
    - refers to an existing ObservablePropertySubClass
    - copies missing fields (unit, description, etc.) from the subclass
    - automatically sets has_observable_property_type
    """

    # Copy inherited values only if not provided
    final_name = name or subclass.name
    final_description = description or subclass.description
    final_unit = unit or getattr(subclass, "unit", None)

    # Build the instance
    instance = ObservableProperty(
        id=id,
        name=final_name,
        description=final_description,
        unit=final_unit,
        has_observable_property_type=[subclass.id],
        **(extra or {})
    )

    return instance