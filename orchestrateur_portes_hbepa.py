                    "garde_fou": "L'expiration n'entraîne pas la rupture du contrat ; examen interactif engagé.",
                },
            )
        else:
            self._journal_audit.enregistrer(
                porte="Porte 2 - Évaluation et sortie",
                role_acteur="Directeur de la conformité RH",
                identifiant_salarie=identifiant_salarie,
                action="CONTROLE_ETAPE_VALIDE",
                details={"jour_controle": str(jour_controle), "statut": profil.statut.value},
            )
        return profil.statut

    def obtenir_profil(self, identifiant_salarie: str) -> Optional[ProfilAmenagement]:
        return self._profils.get(identifiant_salarie)


@dataclass
class RelevePointage:
    id_releve: str
    identifiant_salarie: str
    date: str
    pointage_arrivee_utc: str
    pointage_depart_utc: Optional[str]
    id_session_vpn: str
    mfa_verifie: bool
    classification: CodeClassificationTemps
    heures_enregistrees: float = 0.0
    signale_pour_examen: bool = False
    historique_corrections: List[Dict[str, str]] = field(default_factory=list)


class PorteSecuriteReseauEtPointage:
    """
    Porte 3 : Sécurité réseau (IdP/VPN/MFA) et suivi d'intégrité des présences.
    Vérifie la présence authentifiée à distance sans surveillance intrusive
    et interdit toute fausse certification de travail productif.
    """

    def __init__(self, porte_autorisation: PorteAutorisationAmenagement, journal_audit: JournalAuditImmuable):
        self._porte_autorisation = porte_autorisation
        self._sessions_vpn_actives: Dict[str, str] = {}
        self._releves: Dict[str, RelevePointage] = {}
        self._journal_audit = journal_audit

    def authentifier_session_vpn(self, identifiant_salarie: str, mfa_verifie: bool) -> str:
        if not mfa_verifie:
            self._journal_audit.enregistrer(
                porte="Porte 3 - Sécurité réseau",
                role_acteur="Administrateur sécurité réseau",
                identifiant_salarie=identifiant_salarie,
                action="ECHEC_AUTHENTIFICATION_MFA",
                details={"motif": "Vérification MFA requise"},
            )
            raise PermissionError("L'authentification multifacteurs (MFA) est requise avant la connexion VPN.")

        id_session = f"VPN-{uuid.uuid4().hex[:12].upper()}"
        self._sessions_vpn_actives[identifiant_salarie] = id_session

        self._journal_audit.enregistrer(
            porte="Porte 3 - Sécurité réseau",
            role_acteur="Administrateur sécurité réseau",
            identifiant_salarie=identifiant_salarie,
            action="SESSION_VPN_ETABLIE",
            details={"id_session_vpn": id_session, "mfa_verifie": "True"},
        )
        return id_session

    def pointer_arrivee(self, identifiant_salarie: str, date_str: str) -> RelevePointage:
        profil = self._porte_autorisation.obtenir_profil(identifiant_salarie)
        if not profil or profil.statut != StatutAmenagement.AUTORISE:
            raise PermissionError("Le salarié ne dispose pas d'un profil HBEPA actif et autorisé.")

        id_session_vpn = self._sessions_vpn_actives.get(identifiant_salarie)
        signale = id_session_vpn is None

        releve = RelevePointage(
            id_releve=str(uuid.uuid4()),
            identifiant_salarie=identifiant_salarie,
            date=date_str,
            pointage_arrivee_utc=datetime.now(timezone.utc).isoformat(),
            pointage_depart_utc=None,
            id_session_vpn=id_session_vpn or "SESSION_VPN_MANQUANTE",
            mfa_verifie=not signale,
            classification=CodeClassificationTemps.TEMPS_HBEPA_APPROUVE,
            signale_pour_examen=signale,
        )
        self._releves[releve.id_releve] = releve

        if signale:
            profil.statut = StatutAmenagement.EN_PAUSE_ANOMALIE
            self._journal_audit.enregistrer(
                porte="Porte 3 - Intégrité du pointage",
                role_acteur="Administrateur sécurité réseau",
                identifiant_salarie=identifiant_salarie,
                action="ANOMALIE_SIGNALEE_SANS_VPN",
                details={
                    "id_releve": releve.id_releve,
                    "note": "Signalé pour examen humain ; ne constitue pas automatiquement une fraude.",
                },
            )
        else:
            self._journal_audit.enregistrer(
                porte="Porte 3 - Intégrité du pointage",
                role_acteur="Participant",
                identifiant_salarie=identifiant_salarie,
                action="POINTAGE_ARRIVEE_ENREGISTRE",
                details={
                    "id_releve": releve.id_releve,
                    "classification": releve.classification.value,
                    "id_session_vpn": id_session_vpn,
                },
            )
        return releve

    def pointer_depart(self, id_releve: str, heures_calculees: float) -> RelevePointage:
        releve = self._releves.get(id_releve)
        if not releve:
            raise KeyError(f"Relevé de pointage {id_releve} introuvable.")
        if releve.pointage_depart_utc is not None:
            raise ValueError("Le départ a déjà été enregistré pour ce relevé.")

        releve.pointage_depart_utc = datetime.now(timezone.utc).isoformat()
        releve.heures_enregistrees = round(heures_calculees, 2)

        self._journal_audit.enregistrer(
            porte="Porte 3 - Intégrité du pointage",
            role_acteur="Participant",
            identifiant_salarie=releve.identifiant_salarie,
            action="POINTAGE_DEPART_ENREGISTRE",
            details={
                "id_releve": releve.id_releve,
                "heures_enregistrees": str(releve.heures_enregistrees),
                "classification": releve.classification.value,
            },
        )
        return releve

    def soumettre_correction_temps(self, id_releve: str, heures_corrigees: float, motif: str) -> RelevePointage:
        """Journalise les corrections en toute transparence sans écraser l'historique."""
        releve = self._releves.get(id_releve)
        if not releve:
            raise KeyError(f"Relevé de pointage {id_releve} introuvable.")

        heures_precedentes = releve.heures_enregistrees
        releve.heures_enregistrees = round(heures_corrigees, 2)
        releve.signale_pour_examen = False
        enregistrement_correction = {
            "horodatage_utc": datetime.now(timezone.utc).isoformat(),
            "heures_precedentes": str(heures_precedentes),
            "heures_corrigees": str(releve.heures_enregistrees),
            "motif": motif,
        }
        releve.historique_corrections.append(enregistrement_correction)

        self._journal_audit.enregistrer(
            porte="Porte 3 - Intégrité du pointage",
            role_acteur="Directeur de la conformité RH",
            identifiant_salarie=releve.identifiant_salarie,
            action="CORRECTION_POINTAGE_JOURNALISEE",
            details=enregistrement_correction,
        )
        return releve

    def obtenir_releves_salarie(self, identifiant_salarie: str) -> List[RelevePointage]:
        return [r for r in self._releves.values() if r.identifiant_salarie == identifiant_salarie]


class PortePaieEtTempsDeTravail:
    """
    Porte 4 : Intégration de la paie et conformité de la durée du travail.
    Traite UNIQUEMENT l'identifiant salarié, la période de paie, les heures approuvées
    et le code d'aménagement. Strictement hermétique aux dossiers médicaux.
    """

    def __init__(self, porte_pointage: PorteSecuriteReseauEtPointage, journal_audit: JournalAuditImmuable):
        self._porte_pointage = porte_pointage
        self._journal_audit = journal_audit

    def generer_lot_paie(self, identifiant_salarie: str, periode_paie: str) -> Dict[str, object]:
        releves = self._porte_pointage.obtenir_releves_salarie(identifiant_salarie)
        releves_verifies = [
            r for r in releves
            if r.pointage_depart_utc is not None and not r.signale_pour_examen
        ]

        total_heures_approuvees = round(sum(r.heures_enregistrees for r in releves_verifies), 2)
        alerte_heures_sup = total_heures_approuvees > 40.0

        lot_paie = {
            "identifiant_salarie": identifiant_salarie,
            "periode_paie": periode_paie,
            "heures_approuvees": total_heures_approuvees,
            "code_amenagement": CodeClassificationTemps.TEMPS_HBEPA_APPROUVE.value,
            "examen_heures_supplementaires_signale": alerte_heures_sup,
            "travail_productif_certifie": False,
        }

        self._journal_audit.enregistrer(
            porte="Porte 4 - Paie et durée du travail",
            role_acteur="Service de la paie",
            identifiant_salarie=identifiant_salarie,
            action="LOT_PAIE_GENERE",
            details={
                "periode_paie": periode_paie,
                "heures_approuvees": str(total_heures_approuvees),
                "alerte_heures_sup": str(alerte_heures_sup),
            },
        )
        return lot_paie


class OrchestrateurPortesHBEPA:
    """Coordinateur principal reliant les portes isolées de gouvernance HBEPA."""

    def __init__(self):
        self.journal_audit = JournalAuditImmuable()
        self.porte_medicale = PorteValidationMedicale(self.journal_audit)
        self.porte_autorisation = PorteAutorisationAmenagement(self.porte_medicale, self.journal_audit)
        self.porte_securite_pointage = PorteSecuriteReseauEtPointage(self.porte_autorisation, self.journal_audit)
        self.porte_paie = PortePaieEtTempsDeTravail(self.porte_securite_pointage, self.journal_audit)


if __name__ == "__main__":
    orchestrateur = OrchestrateurPortesHBEPA()
    emp_id = "EMP-2026-0042"

    # Porte 1 : Validation médicale et d'éducation à la conduite
    dossier = DossierClinique(
        identifiant_salarie=emp_id,
        affection_admissible=True,
