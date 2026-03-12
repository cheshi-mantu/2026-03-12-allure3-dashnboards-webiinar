# rm -rf ./allure-results
# rm -rf ./allure-report


# ATTC=$(ls ./tests/attachments | grep test_.*.py)
# FXT=$(ls ./tests/fixtures | grep test_.*.py)
# UNIT_ST=$(ls ./tests/unit | grep test_.*.py)
# UNIT_MN=$(ls ./tests/unit-many | grep test_.*.py)

# for i in $ATTC; do
# 	pytest tests/attachments/$i --alluredir=./allure-results
# 	# pnpm allure generate --config=./allurerc.mjs
# done


# for i in $FXT; do
# 	pytest tests/fixtures/$i --alluredir=./allure-results
# 	# pnpm allure generate --config=./allurerc.mjs
# done

# for i in $UNIT_ST; do
# 	pytest tests/unit/$i --alluredir=./allure-results
# 	# pnpm allure generate --config=./allurerc.mjs
# done

# for i in $UNIT_MN; do
# 	pytest tests/unit-many/$i --alluredir=./allure-results
# 	# pnpm allure generate --config=./allurerc.mjs
# done


# pytest tests/attachments --alluredir=./allure-results
# pytest tests/fixtures --alluredir=./allure-results
# pytest tests/unit* --alluredir=./allure-results

# pnpm allure generate --config=./allurerc.mjs

pnpm allure run --config=./allurerc.mjs -- pytest tests --alluredir=./allure-results