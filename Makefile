pycodestyle:
	pycodestyle-3 --config pycodestyle.conf src/FedoraReview plugins

pylint:
	pylint-3 --rcfile=pylint.conf \
	--msg-template="{path}:{line}: [{msg_id}({symbol}), {obj}] {msg}" \
	src/FedoraReview plugins

black:
	black koji-download-scratch try-fedora-review update-version  src/fedora-create-review src/fedora-review .
