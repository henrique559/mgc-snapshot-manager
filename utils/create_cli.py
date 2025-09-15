from utils.instance_manager import MGCInstance
from datetime import datetime, timedelta
import httpx
from utils.snapshot_utils import SnapshotUtils
from utils.mgcobjects import HttpMethod
from utils.instance_utils import InstanceNotFoundError
from utils.magalu_requests import MagaluRequestPayload, MagaluRequest
from pathlib import Path
import toml
import click

def clean_snapshots(days):
    snapshotutil = SnapshotUtils()

    snapshots = snapshotutil.get_snapshots()

    for snapshot in snapshots:
        if snapshotutil.snapshot_older_than(snapshot["created_at"], days):
            print(snapshotutil.delete_snapshot(snapshot["id"]))
        else:
            print(f"Everything fine with {snapshot["name"]}")

    return

def device_parameter(name, device):
    try:
        my_instance = MGCInstance(name)
    except InstanceNotFoundError as e:
        click.echo(f"[{name}]: {e}")
        return

    vol = my_instance.query_volumes_attached(device)

    if len(vol) < 1:
        click.echo(f"[{my_instance.name}]: Volume {device!r} isn't attached in this instance")
        return

    snapshot = SnapshotUtils(vol[0])
    try:
        snapshot_info = snapshot.create_snapshot()
        click.echo(f"[{my_instance.name}]: Created snapshot for device {device!r}, ID: {snapshot_info}")
    except httpx.HTTPError as e:
        click.echo(f"[{my_instance.name}]: Error while requesting snapshot for this instance ({e})")
        pass
    except Exception as e:
        click.echo(e)
        exit(1)

def file_parameter(file):
    file = Path(file)

    if not file.exists() or not file.is_file():
        raise FileNotFoundError
    else:
        try:
            instances = toml.load(file)["instances"]
        except toml.decoder.TomlDecodeError as e:
            click.echo(f"Error in {file!r}: {e}")
            exit(1)

        for instance in instances.keys():

            instance = instances[instance]
            name = instance["name"]
            device = instance["device"]

            try:
                device_parameter(name, device)
            except Exception as e:
                click.echo(e)
                continue 
