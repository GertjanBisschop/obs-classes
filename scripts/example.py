import click

from obsclass import peh
from obsclass import factories
from linkml_runtime.dumpers import YAMLDumper

"""
SETTING: we want to create a list of observable properties for the different
datasets that will be coming in for multiple studies.
Each study measures the same thing (heart rate) multiple times across multiple timepoints
This code demonstrates how these datasets can be described using ObservableProperties.
There is one single ObservablePropertySubClass peh:HeartRate which contains all/most info
We then create a new instance of this Class for each column in each dataset.
Notice that this instance inherits all details from the class, but that this info
can be overridden if we'd need to do this. For example, one study decides to use a different unit.
""" 
NUM_STUDIES: int = 5
NUM_TIMEPOINTS: int = 3

@click.command()
def main():
    # we create a single HeartRate observable property that will then be reused
    # across the different studies and timepoints as listed below
    obs_prop_subclass = peh.ObservablePropertySubClass(
        id='peh:HeartRate',
        name='HeartRate',
        description='A heartrate measurement.',
        subClassOf='peh:ObservableProperty',
        unit="bpm"
    )

    study_list = [f"study-{i}" for i in range(NUM_STUDIES)]
    time_point_list = [f"tp-{i}" for i in range(NUM_TIMEPOINTS)]
    observable_properties = []
    # ObservableProperty instance
    # Each separate column in each dataset requires a unique observable property
    # Here we are going to pretend each study is only measuring heartrates at
    # different points in time
    for study in study_list:
        for time_point in time_point_list:
            obs_prop = factories.instantiate_observable_property(
                obs_prop_subclass,
                id='peh:a7ff3e0e-917e-4232-b433-cf62cfa8aaf4',
                name=f'HeartRateMeasurement-{study}-{time_point}',
                description=f'A HeartRateMeasurement for Study {study} and timepoint {time_point}',
            )
            observable_properties.append(obs_prop)
    
    # Root container instance: technical detail will be abstracted out
    container = peh.Container(
        observable_property_subclasses=[obs_prop_subclass],
        observable_properties=[obs_prop]
    )

    # Serialize to YAML
    print("--------------- serialization -----------------")
    print(YAMLDumper().dumps(container))


if __name__ == "__main__":
    main()