import os, pytest, tempfile, shutil
from app.db import engine
from app.models import Base

@pytest.fixture(scope="session", autouse=True)
def temp_db_for_tests():
    tmpdir = tempfile.mkdtemp(prefix="drsdb_")
    db_path = os.path.join(tmpdir, "test.db")
    os.environ["DRS_DB_URL"] = f"sqlite:///{db_path}"

    # Create schema on this DB
    Base.metadata.create_all(bind=engine)
    yield

    shutil.rmtree(tmpdir, ignore_errors=True)
    os.environ.pop("DRS_DB_URL", None)
