from .incident import IncidentAgent
from .weather import WeatherAgent
from .shelter import ShelterAgent
from .medical import MedicalAgent
from .resource import ResourceAgent
from .alert import AlertAgent
AGENTS={"incident":IncidentAgent(),"weather":WeatherAgent(),"shelter":ShelterAgent(),"medical":MedicalAgent(),"resource":ResourceAgent(),"alert":AlertAgent()}
