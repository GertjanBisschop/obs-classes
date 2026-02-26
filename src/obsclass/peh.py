# Auto generated from schema.yaml by pythongen.py version: 0.0.1
# Generation date: 2026-02-26T12:06:05
# Schema: PEH-Ontology
#
# id: https://w3id.org/peh/terms
# description:
# license: https://creativecommons.org/publicdomain/zero/1.0/

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)

from linkml_runtime.linkml_model.types import String, Uriorcurie
from linkml_runtime.utils.metamodelcore import URIorCURIE

metamodel_version = "1.7.0"
version = None

# Namespaces
DCTERMS = CurieNamespace('dcterms', 'http://purl.org/dc/terms/')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
OWL = CurieNamespace('owl', 'http://www.w3.org/2002/07/owl#')
PEH = CurieNamespace('peh', 'http://w3id.org/peh/terms/')
RDF = CurieNamespace('rdf', 'http://www.w3.org/1999/02/22-rdf-syntax-ns#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
SCHEMA = CurieNamespace('schema', 'http://schema.org/')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = PEH


# Types

# Class references
class ObservablePropertyId(URIorCURIE):
    pass


class ObservablePropertySubClassId(URIorCURIE):
    pass


class IndicatorSubClassId(URIorCURIE):
    pass


@dataclass(repr=False)
class Container(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = OWL["Ontology"]
    class_class_curie: ClassVar[str] = "owl:Ontology"
    class_name: ClassVar[str] = "Container"
    class_model_uri: ClassVar[URIRef] = PEH.Container

    observable_property_subclasses: Optional[Union[dict[Union[str, ObservablePropertySubClassId], Union[dict, "ObservablePropertySubClass"]], list[Union[dict, "ObservablePropertySubClass"]]]] = empty_dict()
    observable_properties: Optional[Union[dict[Union[str, ObservablePropertyId], Union[dict, "ObservableProperty"]], list[Union[dict, "ObservableProperty"]]]] = empty_dict()
    indicator_subclasses: Optional[Union[dict[Union[str, IndicatorSubClassId], Union[dict, "IndicatorSubClass"]], list[Union[dict, "IndicatorSubClass"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="observable_property_subclasses", slot_type=ObservablePropertySubClass, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="observable_properties", slot_type=ObservableProperty, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="indicator_subclasses", slot_type=IndicatorSubClass, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ObservableProperty(YAMLRoot):
    """
    Root class ObservableProperties.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PEH["ObservableProperty"]
    class_class_curie: ClassVar[str] = "peh:ObservableProperty"
    class_name: ClassVar[str] = "ObservableProperty"
    class_model_uri: ClassVar[URIRef] = PEH.ObservableProperty

    id: Union[str, ObservablePropertyId] = None
    name: Optional[str] = None
    description: Optional[str] = None
    has_observable_property_type: Optional[Union[Union[dict, "Any"], list[Union[dict, "Any"]]]] = empty_list()
    unit: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ObservablePropertyId):
            self.id = ObservablePropertyId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.unit is not None and not isinstance(self.unit, str):
            self.unit = str(self.unit)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ObservablePropertySubClass(YAMLRoot):
    """
    Template class used to generate OWL Classes.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = OWL["Class"]
    class_class_curie: ClassVar[str] = "owl:Class"
    class_name: ClassVar[str] = "ObservablePropertySubClass"
    class_model_uri: ClassVar[URIRef] = PEH.ObservablePropertySubClass

    id: Union[str, ObservablePropertySubClassId] = None
    name: Optional[str] = None
    description: Optional[str] = None
    subClassOf: Optional[Union[str, ObservablePropertyId]] = None
    unit: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ObservablePropertySubClassId):
            self.id = ObservablePropertySubClassId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.subClassOf is not None and not isinstance(self.subClassOf, ObservablePropertyId):
            self.subClassOf = ObservablePropertyId(self.subClassOf)

        if self.unit is not None and not isinstance(self.unit, str):
            self.unit = str(self.unit)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class IndicatorSubClass(YAMLRoot):
    """
    Template class used to generate OWL Classes.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = OWL["Class"]
    class_class_curie: ClassVar[str] = "owl:Class"
    class_name: ClassVar[str] = "IndicatorSubClass"
    class_model_uri: ClassVar[URIRef] = PEH.IndicatorSubClass

    id: Union[str, IndicatorSubClassId] = None
    name: Optional[str] = None
    description: Optional[str] = None
    subClassOf: Optional[Union[str, ObservablePropertyId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, IndicatorSubClassId):
            self.id = IndicatorSubClassId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.subClassOf is not None and not isinstance(self.subClassOf, ObservablePropertyId):
            self.subClassOf = ObservablePropertyId(self.subClassOf)

        super().__post_init__(**kwargs)


Any = Any

# Enumerations


# Slots
class slots:
    pass

slots.id = Slot(uri=PEH.id, name="id", curie=PEH.curie('id'),
                   model_uri=PEH.id, domain=None, range=URIRef)

slots.has_observable_property_type = Slot(uri=RDF.type, name="has_observable_property_type", curie=RDF.curie('type'),
                   model_uri=PEH.has_observable_property_type, domain=None, range=Optional[Union[Union[dict, Any], list[Union[dict, Any]]]])

slots.name = Slot(uri=RDFS.label, name="name", curie=RDFS.curie('label'),
                   model_uri=PEH.name, domain=None, range=Optional[str])

slots.description = Slot(uri=DCTERMS.description, name="description", curie=DCTERMS.curie('description'),
                   model_uri=PEH.description, domain=None, range=Optional[str])

slots.subClassOf = Slot(uri=RDFS.subClassOf, name="subClassOf", curie=RDFS.curie('subClassOf'),
                   model_uri=PEH.subClassOf, domain=None, range=Optional[Union[str, ObservablePropertyId]])

slots.observable_property_subclasses = Slot(uri=PEH.observable_property_subclasses, name="observable_property_subclasses", curie=PEH.curie('observable_property_subclasses'),
                   model_uri=PEH.observable_property_subclasses, domain=None, range=Optional[Union[dict[Union[str, ObservablePropertySubClassId], Union[dict, ObservablePropertySubClass]], list[Union[dict, ObservablePropertySubClass]]]])

slots.indicator_subclasses = Slot(uri=PEH.indicator_subclasses, name="indicator_subclasses", curie=PEH.curie('indicator_subclasses'),
                   model_uri=PEH.indicator_subclasses, domain=None, range=Optional[Union[dict[Union[str, IndicatorSubClassId], Union[dict, IndicatorSubClass]], list[Union[dict, IndicatorSubClass]]]])

slots.observable_properties = Slot(uri=PEH.observable_properties, name="observable_properties", curie=PEH.curie('observable_properties'),
                   model_uri=PEH.observable_properties, domain=None, range=Optional[Union[dict[Union[str, ObservablePropertyId], Union[dict, ObservableProperty]], list[Union[dict, ObservableProperty]]]])

slots.unit = Slot(uri=PEH.unit, name="unit", curie=PEH.curie('unit'),
                   model_uri=PEH.unit, domain=None, range=Optional[str])

