from pathlib import Path
import sys
p=Path(sys.argv[1])/'server/CGameHandler.cpp'
s=p.read_text()
a=s.index('\tconst auto gold =',s.index('void CGameHandler::transferWarSpoils'))
z=s.index('\n}\n',a)
s=s[:a]+'''	const auto cap = std::min<std::int64_t>(GameConstants::PLAYER_RESOURCES_CAP, std::numeric_limits<TResource>::max());
	SetResources debit;
	debit.mode = ChangeValueMode::RELATIVE;
	debit.player = loser;
	SetResources credit;
	credit.mode = ChangeValueMode::RELATIVE;
	credit.player = victor;
	InfoWindow gain;
	gain.player = victor;
	InfoWindow loss;
	loss.player = loser;
	bool transferred = false;
	for (size_t i = 0; i < losingPlayer->resources.size(); ++i)
	{
		if (!elimination && i != GameResID(EGameResID::GOLD).getNum())
			continue;
		const auto amount = spoilsOfWar::goldTransfer(losingPlayer->resources[i], winningPlayer->resources[i], cap,
			elimination ? spoilsOfWar::FULL_TREASURY_BPS : std::min(basisPoints, spoilsOfWar::MAX_BATTLE_BPS));
		if (amount <= 0)
			continue;
		transferred = true;
		debit.res[i] = -static_cast<TResource>(amount);
		credit.res[i] = static_cast<TResource>(amount);
		gain.components.emplace_back(ComponentType::RESOURCE, GameResID(static_cast<int>(i)), static_cast<TResource>(amount));
		loss.components.emplace_back(ComponentType::RESOURCE, GameResID(static_cast<int>(i)), static_cast<TResource>(amount));
	}
	if (!transferred)
		return;
	sendAndApply(static_cast<CPackForClient &>(debit));
	sendAndApply(static_cast<CPackForClient &>(credit));
	logGlobal->info("Spoils of War: %s -> %s (%s)", loser.toString(), victor.toString(), elimination ? "elimination" : "battle");
	if (winningPlayer->isHuman())
	{
		gain.text.appendRawString(elimination ? "Enemy eliminated! Treasury captured. / Wrogie krolestwo upadlo! Przejete zasoby:" : "Spoils of war / Lupy wojenne:");
		sendAndApply(gain);
	}
	if (losingPlayer->isHuman())
	{
		loss.text.appendRawString("Resources lost / Utracone zasoby:");
		sendAndApply(loss);
	}'''+s[z:]
p.write_text(s)
