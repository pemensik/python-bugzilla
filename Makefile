pycodestyle:
	python3 -m pycodestyle --config pycodestyle.conf koji-download-scratch try-fedora-review try-fedora-create-review update-version src/fedora-create-review src/fedora-review .

flake8:
	python3 -m flake8 --config pycodestyle.conf koji-download-scratch try-fedora-review try-fedora-create-review update-version src/fedora-create-review src/fedora-review .

pylint:
	python3 -m pylint --rcfile=pylint.conf \
	--msg-template="{path}:{line}: [{msg_id}({symbol}), {obj}] {msg}" \
	src/FedoraReview plugins

black:
	python3 -m black koji-download-scratch try-fedora-review try-fedora-create-review update-version src/fedora-create-review src/fedora-review .
