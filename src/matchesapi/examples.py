matches = [
    {
        "md5": "1130EDDAA13F63F9CCA8DAF58DFE8009",
        "matches": [
            {
                "signature": {
                    "accession": "G3DSA:3.40.50.720",
                    "name": None,
                    "description": "NAD(P)-binding Rossmann-like Domain",
                    "type": "Homologous_superfamily",
                    "signatureLibraryRelease": {
                        "library": "CATH-Gene3D",
                        "version": "4.3.0",
                    },
                    "entry": None,
                },
                "model-ac": "1obfO01",
                "score": 484.0,
                "evalue": 7.6e-145,
                "locations": [
                    {
                        "start": 3,
                        "end": 331,
                        "hmmStart": 1,
                        "hmmEnd": 324,
                        "hmmLength": 325,
                        "evalue": 8.5e-145,
                        "score": 483.8,
                        "location-fragments": [
                            {"start": 3, "end": 156, "dc-status": "C_TERMINAL_DISC"},
                            {"start": 323, "end": 331, "dc-status": "N_TERMINAL_DISC"},
                        ],
                        "hmmBounds": "N_TERMINAL_COMPLETE",
                        "envelopeStart": 3,
                        "envelopeEnd": 332,
                    }
                ],
                "source": "CATH-Gene3D",
            },
            {
                "signature": {
                    "accession": "G3DSA:3.30.360.10",
                    "name": None,
                    "description": "Dihydrodipicolinate Reductase; domain 2",
                    "type": "Homologous_superfamily",
                    "signatureLibraryRelease": {
                        "library": "CATH-Gene3D",
                        "version": "4.3.0",
                    },
                    "entry": {
                        "accession": "IPR064897",
                        "name": "DapB-like_C_sf",
                        "description": "4-hydroxy-tetrahydrodipicolinate reductase-like, C-terminal domain superfamily",
                        "type": "Homologous_superfamily",
                        "parent": None,
                    },
                },
                "model-ac": "1obfO02",
                "score": 484.0,
                "evalue": 7.6e-145,
                "locations": [
                    {
                        "start": 157,
                        "end": 322,
                        "hmmStart": 1,
                        "hmmEnd": 324,
                        "hmmLength": 325,
                        "evalue": 8.5e-145,
                        "score": 483.8,
                        "location-fragments": [
                            {"start": 157, "end": 322, "dc-status": "CONTINUOUS"}
                        ],
                        "hmmBounds": "N_TERMINAL_COMPLETE",
                        "envelopeStart": 3,
                        "envelopeEnd": 332,
                    }
                ],
                "source": "CATH-Gene3D",
            },
            {
                "signature": {
                    "accession": "cd18126",
                    "name": "GAPDH_I_C",
                    "description": "C-terminal catalytic domain of type I glyceraldehyde-3-phosphate dehydrogenase (GAPDH) and similar proteins",
                    "type": "Domain",
                    "signatureLibraryRelease": {"library": "CDD", "version": "3.21"},
                    "entry": None,
                },
                "model-ac": "cd18126",
                "locations": [
                    {
                        "start": 158,
                        "end": 323,
                        "evalue": 2.36785e-101,
                        "score": 293.978,
                        "location-fragments": [
                            {"start": 158, "end": 323, "dc-status": "CONTINUOUS"}
                        ],
                        "sites": [
                            {
                                "description": "NAD binding site",
                                "numLocations": 3,
                                "siteLocations": [
                                    {"start": 158, "end": 158, "residue": "C"},
                                    {"start": 188, "end": 188, "residue": "T"},
                                    {"start": 322, "end": 322, "residue": "N"},
                                ],
                            },
                            {
                                "description": "tetramer interface",
                                "numLocations": 56,
                                "siteLocations": [
                                    {"start": 177, "end": 177, "residue": "E"},
                                    {"start": 178, "end": 178, "residue": "S"},
                                    {"start": 179, "end": 179, "residue": "G"},
                                    {"start": 180, "end": 180, "residue": "L"},
                                    {"start": 181, "end": 181, "residue": "M"},
                                    {"start": 182, "end": 182, "residue": "T"},
                                    {"start": 184, "end": 184, "residue": "I"},
                                    {"start": 187, "end": 187, "residue": "F"},
                                    {"start": 188, "end": 188, "residue": "T"},
                                    {"start": 189, "end": 189, "residue": "N"},
                                    {"start": 191, "end": 191, "residue": "Q"},
                                    {"start": 192, "end": 192, "residue": "V"},
                                    {"start": 193, "end": 193, "residue": "L"},
                                    {"start": 194, "end": 194, "residue": "T"},
                                    {"start": 195, "end": 195, "residue": "D"},
                                    {"start": 196, "end": 196, "residue": "V"},
                                    {"start": 197, "end": 197, "residue": "Y"},
                                    {"start": 201, "end": 201, "residue": "K"},
                                    {"start": 202, "end": 202, "residue": "R"},
                                    {"start": 204, "end": 204, "residue": "A"},
                                    {"start": 205, "end": 205, "residue": "R"},
                                    {"start": 207, "end": 207, "residue": "A"},
                                    {"start": 208, "end": 208, "residue": "V"},
                                    {"start": 209, "end": 209, "residue": "S"},
                                    {"start": 210, "end": 210, "residue": "S"},
                                    {"start": 211, "end": 211, "residue": "M"},
                                    {"start": 212, "end": 212, "residue": "I"},
                                    {"start": 213, "end": 213, "residue": "P"},
                                    {"start": 231, "end": 231, "residue": "G"},
                                    {"start": 232, "end": 232, "residue": "R"},
                                    {"start": 234, "end": 234, "residue": "D"},
                                    {"start": 235, "end": 235, "residue": "G"},
                                    {"start": 236, "end": 236, "residue": "F"},
                                    {"start": 238, "end": 238, "residue": "M"},
                                    {"start": 240, "end": 240, "residue": "V"},
                                    {"start": 241, "end": 241, "residue": "P"},
                                    {"start": 242, "end": 242, "residue": "T"},
                                    {"start": 243, "end": 243, "residue": "I"},
                                    {"start": 245, "end": 245, "residue": "V"},
                                    {"start": 249, "end": 249, "residue": "D"},
                                    {"start": 251, "end": 251, "residue": "T"},
                                    {"start": 253, "end": 253, "residue": "V"},
                                    {"start": 284, "end": 284, "residue": "L"},
                                    {"start": 285, "end": 285, "residue": "P"},
                                    {"start": 286, "end": 286, "residue": "L"},
                                    {"start": 287, "end": 287, "residue": "V"},
                                    {"start": 288, "end": 288, "residue": "S"},
                                    {"start": 289, "end": 289, "residue": "I"},
                                    {"start": 290, "end": 290, "residue": "D"},
                                    {"start": 301, "end": 301, "residue": "D"},
                                    {"start": 303, "end": 303, "residue": "S"},
                                    {"start": 304, "end": 304, "residue": "Q"},
                                    {"start": 311, "end": 311, "residue": "G"},
                                    {"start": 313, "end": 313, "residue": "L"},
                                    {"start": 315, "end": 315, "residue": "K"},
                                    {"start": 319, "end": 319, "residue": "W"},
                                ],
                            },
                        ],
                    }
                ],
                "source": "CDD",
            },
            {
                "signature": {
                    "accession": "cd05214",
                    "name": "GAPDH_I_N",
                    "description": "N-terminal NAD(P)-binding domain of type I glyceraldehyde-3-phosphate dehydrogenase (GAPDH) and similar proteins",
                    "type": "Domain",
                    "signatureLibraryRelease": {"library": "CDD", "version": "3.21"},
                    "entry": None,
                },
                "model-ac": "cd05214",
                "locations": [
                    {
                        "start": 3,
                        "end": 157,
                        "evalue": 2.08401e-80,
                        "score": 240.373,
                        "location-fragments": [
                            {"start": 3, "end": 157, "dc-status": "CONTINUOUS"}
                        ],
                        "sites": [
                            {
                                "description": "NAD(P) binding site",
                                "numLocations": 19,
                                "siteLocations": [
                                    {"start": 8, "end": 8, "residue": "N"},
                                    {"start": 9, "end": 9, "residue": "G"},
                                    {"start": 10, "end": 10, "residue": "Y"},
                                    {"start": 11, "end": 11, "residue": "G"},
                                    {"start": 12, "end": 12, "residue": "R"},
                                    {"start": 13, "end": 13, "residue": "I"},
                                    {"start": 39, "end": 39, "residue": "N"},
                                    {"start": 40, "end": 40, "residue": "A"},
                                    {"start": 41, "end": 41, "residue": "M"},
                                    {"start": 42, "end": 42, "residue": "G"},
                                    {"start": 83, "end": 83, "residue": "T"},
                                    {"start": 84, "end": 84, "residue": "R"},
                                    {"start": 102, "end": 102, "residue": "C"},
                                    {"start": 103, "end": 103, "residue": "S"},
                                    {"start": 104, "end": 104, "residue": "G"},
                                    {"start": 105, "end": 105, "residue": "K"},
                                    {"start": 106, "end": 106, "residue": "F"},
                                    {"start": 126, "end": 126, "residue": "S"},
                                    {"start": 127, "end": 127, "residue": "A"},
                                ],
                            },
                            {
                                "description": "tetramer interface",
                                "numLocations": 10,
                                "siteLocations": [
                                    {"start": 12, "end": 12, "residue": "R"},
                                    {"start": 15, "end": 15, "residue": "R"},
                                    {"start": 46, "end": 46, "residue": "I"},
                                    {"start": 49, "end": 49, "residue": "H"},
                                    {"start": 50, "end": 50, "residue": "L"},
                                    {"start": 52, "end": 52, "residue": "Q"},
                                    {"start": 53, "end": 53, "residue": "Y"},
                                    {"start": 54, "end": 54, "residue": "D"},
                                    {"start": 55, "end": 55, "residue": "S"},
                                    {"start": 59, "end": 59, "residue": "R"},
                                ],
                            },
                        ],
                    }
                ],
                "source": "CDD",
            },
            {
                "signature": {
                    "accession": "PTHR43148",
                    "name": None,
                    "description": "GLYCERALDEHYDE-3-PHOSPHATE DEHYDROGENASE 2",
                    "type": "Family",
                    "signatureLibraryRelease": {
                        "library": "PANTHER",
                        "version": "19.0",
                    },
                    "entry": {
                        "accession": "IPR020831",
                        "name": "GlycerAld/Erythrose_P_DH",
                        "description": "Glyceraldehyde/Erythrose phosphate dehydrogenase family",
                        "type": "Family",
                        "parent": None,
                    },
                },
                "model-ac": "PTHR43148",
                "ancestralNode": None,
                "evalue": 4.1e-129,
                "score": 442.0,
                "locations": [
                    {
                        "start": 2,
                        "end": 337,
                        "evalue": 4.1e-129,
                        "score": 442.0,
                        "hmmStart": 5,
                        "hmmEnd": 338,
                        "hmmLength": 343,
                        "hmmBounds": "INCOMPLETE",
                        "envelopeStart": 1,
                        "envelopeEnd": 340,
                        "location-fragments": [
                            {"start": 2, "end": 337, "dc-status": "CONTINUOUS"}
                        ],
                    }
                ],
                "source": "PANTHER",
            },
            {
                "signature": {
                    "accession": "PF02800",
                    "name": "Gp_dh_C",
                    "description": "Glyceraldehyde 3-phosphate dehydrogenase, C-terminal domain",
                    "type": "Domain",
                    "signatureLibraryRelease": {"library": "Pfam", "version": "38.2"},
                    "entry": {
                        "accession": "IPR020829",
                        "name": "GlycerAld_3-P_DH_cat",
                        "description": "Glyceraldehyde 3-phosphate dehydrogenase, catalytic domain",
                        "type": "Domain",
                        "parent": None,
                    },
                },
                "model-ac": "PF02800",
                "score": 225.2,
                "evalue": 1.4e-63,
                "locations": [
                    {
                        "start": 157,
                        "end": 322,
                        "hmmStart": 1,
                        "hmmEnd": 165,
                        "hmmLength": 165,
                        "evalue": 2e-63,
                        "score": 224.6,
                        "location-fragments": [
                            {"start": 157, "end": 322, "dc-status": "CONTINUOUS"}
                        ],
                        "hmmBounds": "COMPLETE",
                        "envelopeStart": 157,
                        "envelopeEnd": 322,
                    }
                ],
                "source": "Pfam",
            },
            {
                "signature": {
                    "accession": "PF00044",
                    "name": "Gp_dh_N",
                    "description": "Glyceraldehyde 3-phosphate dehydrogenase, NAD binding domain",
                    "type": "Domain",
                    "signatureLibraryRelease": {"library": "Pfam", "version": "38.2"},
                    "entry": {
                        "accession": "IPR020828",
                        "name": "GlycerAld_3-P_DH_NAD(P)-bd",
                        "description": "Glyceraldehyde 3-phosphate dehydrogenase, NAD(P) binding domain",
                        "type": "Domain",
                        "parent": None,
                    },
                },
                "model-ac": "PF00044",
                "score": 124.3,
                "evalue": 7.1e-33,
                "locations": [
                    {
                        "start": 3,
                        "end": 109,
                        "hmmStart": 1,
                        "hmmEnd": 101,
                        "hmmLength": 101,
                        "evalue": 1.5e-32,
                        "score": 123.2,
                        "location-fragments": [
                            {"start": 3, "end": 109, "dc-status": "CONTINUOUS"}
                        ],
                        "hmmBounds": "COMPLETE",
                        "envelopeStart": 3,
                        "envelopeEnd": 109,
                    }
                ],
                "source": "Pfam",
            },
            {
                "signature": {
                    "accession": "PIRSF000149",
                    "name": "GAP_DH",
                    "description": "Glyceraldehyde-3-phosphate dehydrogenase",
                    "type": "Family",
                    "signatureLibraryRelease": {"library": "PIRSF", "version": "3.10"},
                    "entry": {
                        "accession": "IPR020831",
                        "name": "GlycerAld/Erythrose_P_DH",
                        "description": "Glyceraldehyde/Erythrose phosphate dehydrogenase family",
                        "type": "Family",
                        "parent": None,
                    },
                },
                "model-ac": "PIRSF000149",
                "score": 432.2,
                "evalue": 3.6e-130,
                "locations": [
                    {
                        "start": 1,
                        "end": 338,
                        "hmmStart": 1,
                        "hmmEnd": 337,
                        "hmmLength": 341,
                        "evalue": 3.6e-130,
                        "score": 432.2,
                        "location-fragments": [
                            {"start": 1, "end": 338, "dc-status": "CONTINUOUS"}
                        ],
                        "hmmBounds": "N_TERMINAL_COMPLETE",
                        "envelopeStart": 1,
                        "envelopeEnd": 340,
                    }
                ],
                "source": "PIRSF",
            },
            {
                "signature": {
                    "accession": "PIRSR000149-1",
                    "name": "PIRSR000149-1",
                    "description": None,
                    "type": "Region",
                    "signatureLibraryRelease": {
                        "library": "PIRSR",
                        "version": "2025_05",
                    },
                    "entry": None,
                },
                "model-ac": "PIRSR000149-1",
                "score": 432.8,
                "evalue": 2.7e-130,
                "locations": [
                    {
                        "start": 1,
                        "end": 338,
                        "hmmStart": 1,
                        "hmmEnd": 337,
                        "hmmLength": 341,
                        "evalue": 2.7e-130,
                        "score": 432.8,
                        "location-fragments": [
                            {"start": 1, "end": 338, "dc-status": "CONTINUOUS"}
                        ],
                        "hmmBounds": "N_TERMINAL_COMPLETE",
                        "envelopeStart": 1,
                        "envelopeEnd": 340,
                        "sites": [
                            {
                                "description": "ACT_SITE: Nucleophile",
                                "numLocations": 1,
                                "siteLocations": [
                                    {"start": 158, "end": 158, "residue": "C"}
                                ],
                            }
                        ],
                    }
                ],
                "source": "PIRSR",
            },
            {
                "signature": {
                    "accession": "PIRSR000149-2",
                    "name": "PIRSR000149-2",
                    "description": None,
                    "type": "Region",
                    "signatureLibraryRelease": {
                        "library": "PIRSR",
                        "version": "2025_05",
                    },
                    "entry": None,
                },
                "model-ac": "PIRSR000149-2",
                "score": 432.8,
                "evalue": 2.7e-130,
                "locations": [
                    {
                        "start": 1,
                        "end": 338,
                        "hmmStart": 1,
                        "hmmEnd": 337,
                        "hmmLength": 341,
                        "evalue": 2.7e-130,
                        "score": 432.8,
                        "location-fragments": [
                            {"start": 1, "end": 338, "dc-status": "CONTINUOUS"}
                        ],
                        "hmmBounds": "N_TERMINAL_COMPLETE",
                        "envelopeStart": 1,
                        "envelopeEnd": 340,
                        "sites": [
                            {
                                "description": "REGION: Glyceraldehyde 3-phosphate binding",
                                "numLocations": 2,
                                "siteLocations": [
                                    {"start": 157, "end": 159, "residue": "SCT"},
                                    {"start": 216, "end": 217, "residue": "TG"},
                                ],
                            },
                            {
                                "description": "BINDING: Glyceraldehyde 3-phosphate",
                                "numLocations": 2,
                                "siteLocations": [
                                    {"start": 188, "end": 188, "residue": "T"},
                                    {"start": 239, "end": 239, "residue": "R"},
                                ],
                            },
                        ],
                    }
                ],
                "source": "PIRSR",
            },
            {
                "signature": {
                    "accession": "PIRSR000149-3",
                    "name": "PIRSR000149-3",
                    "description": None,
                    "type": "Region",
                    "signatureLibraryRelease": {
                        "library": "PIRSR",
                        "version": "2025_05",
                    },
                    "entry": None,
                },
                "model-ac": "PIRSR000149-3",
                "score": 432.8,
                "evalue": 2.7e-130,
                "locations": [
                    {
                        "start": 1,
                        "end": 338,
                        "hmmStart": 1,
                        "hmmEnd": 337,
                        "hmmLength": 341,
                        "evalue": 2.7e-130,
                        "score": 432.8,
                        "location-fragments": [
                            {"start": 1, "end": 338, "dc-status": "CONTINUOUS"}
                        ],
                        "hmmBounds": "N_TERMINAL_COMPLETE",
                        "envelopeStart": 1,
                        "envelopeEnd": 340,
                        "sites": [
                            {
                                "description": "BINDING: NAD",
                                "numLocations": 2,
                                "siteLocations": [
                                    {"start": 126, "end": 126, "residue": "S"},
                                    {"start": 322, "end": 322, "residue": "N"},
                                ],
                            },
                            {
                                "description": "NP_BIND: NAD",
                                "numLocations": 1,
                                "siteLocations": [
                                    {"start": 12, "end": 13, "residue": "RI"}
                                ],
                            },
                            {
                                "description": "BINDING: NAD; via carbonyl oxygen",
                                "numLocations": 1,
                                "siteLocations": [
                                    {"start": 84, "end": 84, "residue": "R"}
                                ],
                            },
                        ],
                    }
                ],
                "source": "PIRSR",
            },
            {
                "signature": {
                    "accession": "PIRSR000149-4",
                    "name": "PIRSR000149-4",
                    "description": None,
                    "type": "Region",
                    "signatureLibraryRelease": {
                        "library": "PIRSR",
                        "version": "2025_05",
                    },
                    "entry": None,
                },
                "model-ac": "PIRSR000149-4",
                "score": 432.8,
                "evalue": 2.7e-130,
                "locations": [
                    {
                        "start": 1,
                        "end": 338,
                        "hmmStart": 1,
                        "hmmEnd": 337,
                        "hmmLength": 341,
                        "evalue": 2.7e-130,
                        "score": 432.8,
                        "location-fragments": [
                            {"start": 1, "end": 338, "dc-status": "CONTINUOUS"}
                        ],
                        "hmmBounds": "N_TERMINAL_COMPLETE",
                        "envelopeStart": 1,
                        "envelopeEnd": 340,
                        "sites": [
                            {
                                "description": "SITE: Activates thiol group during catalysis",
                                "numLocations": 1,
                                "siteLocations": [
                                    {"start": 185, "end": 185, "residue": "H"}
                                ],
                            }
                        ],
                    }
                ],
                "source": "PIRSR",
            },
            {
                "signature": {
                    "accession": "PIRSR025648-1",
                    "name": "PIRSR025648-1",
                    "description": None,
                    "type": "Region",
                    "signatureLibraryRelease": {
                        "library": "PIRSR",
                        "version": "2025_05",
                    },
                    "entry": None,
                },
                "model-ac": "PIRSR025648-1",
                "score": 14.7,
                "evalue": 0.004,
                "locations": [
                    {
                        "start": 3,
                        "end": 38,
                        "hmmStart": 2,
                        "hmmEnd": 31,
                        "hmmLength": 245,
                        "evalue": 0.004,
                        "score": 14.7,
                        "location-fragments": [
                            {"start": 3, "end": 38, "dc-status": "CONTINUOUS"}
                        ],
                        "hmmBounds": "INCOMPLETE",
                        "envelopeStart": 2,
                        "envelopeEnd": 57,
                        "sites": [
                            {
                                "description": "NP_BIND: NADP",
                                "numLocations": 1,
                                "siteLocations": [
                                    {"start": 10, "end": 13, "residue": "YGRI"}
                                ],
                            }
                        ],
                    }
                ],
                "source": "PIRSR",
            },
            {
                "signature": {
                    "accession": "PR00078",
                    "name": "G3PDHDRGNASE",
                    "description": None,
                    "type": "Family",
                    "signatureLibraryRelease": {"library": "PRINTS", "version": "42.0"},
                    "entry": {
                        "accession": "IPR020831",
                        "name": "GlycerAld/Erythrose_P_DH",
                        "description": "Glyceraldehyde/Erythrose phosphate dehydrogenase family",
                        "type": "Family",
                        "parent": None,
                    },
                },
                "model-ac": "PR00078",
                "evalue": 1.4e-37,
                "graphscan": "IIIII",
                "locations": [
                    {
                        "start": 115,
                        "end": 128,
                        "pvalue": 69.02,
                        "score": 1.41e-08,
                        "motifNumber": 1,
                        "location-fragments": [
                            {"start": 115, "end": 128, "dc-status": "CONTINUOUS"}
                        ],
                    },
                    {
                        "start": 152,
                        "end": 170,
                        "pvalue": 77.38,
                        "score": 4.63e-12,
                        "motifNumber": 2,
                        "location-fragments": [
                            {"start": 152, "end": 170, "dc-status": "CONTINUOUS"}
                        ],
                    },
                    {
                        "start": 179,
                        "end": 195,
                        "pvalue": 58.39,
                        "score": 2.3e-08,
                        "motifNumber": 3,
                        "location-fragments": [
                            {"start": 179, "end": 195, "dc-status": "CONTINUOUS"}
                        ],
                    },
                    {
                        "start": 235,
                        "end": 252,
                        "pvalue": 68.73,
                        "score": 3.51e-11,
                        "motifNumber": 4,
                        "location-fragments": [
                            {"start": 235, "end": 252, "dc-status": "CONTINUOUS"}
                        ],
                    },
                    {
                        "start": 275,
                        "end": 290,
                        "pvalue": 50.39,
                        "score": 2.58e-06,
                        "motifNumber": 5,
                        "location-fragments": [
                            {"start": 275, "end": 290, "dc-status": "CONTINUOUS"}
                        ],
                    },
                ],
                "source": "PRINTS",
            },
            {
                "signature": {
                    "accession": "G3DSA:3.40.50.720:FF:000001",
                    "name": None,
                    "description": "Glyceraldehyde-3-phosphate dehydrogenase",
                    "type": "Region",
                    "signatureLibraryRelease": {
                        "library": "CATH-FunFam",
                        "version": "4.3.0",
                    },
                    "entry": None,
                },
                "model-ac": "3.40.50.720-FF-000001",
                "score": 192.6,
                "evalue": 1.3e-56,
                "locations": [
                    {
                        "start": 3,
                        "end": 161,
                        "hmmStart": 1,
                        "hmmEnd": 154,
                        "hmmLength": 161,
                        "evalue": 3.6e-56,
                        "score": 191.2,
                        "location-fragments": [
                            {"start": 3, "end": 161, "dc-status": "CONTINUOUS"}
                        ],
                        "hmmBounds": "N_TERMINAL_COMPLETE",
                        "envelopeStart": 3,
                        "envelopeEnd": 165,
                    }
                ],
                "source": "CATH-FunFam",
            },
            {
                "signature": {
                    "accession": "G3DSA:3.30.360.10:FF:000002",
                    "name": None,
                    "description": "Glyceraldehyde-3-phosphate dehydrogenase",
                    "type": "Region",
                    "signatureLibraryRelease": {
                        "library": "CATH-FunFam",
                        "version": "4.3.0",
                    },
                    "entry": None,
                },
                "model-ac": "3.30.360.10-FF-000002",
                "score": 240.3,
                "evalue": 3.9e-71,
                "locations": [
                    {
                        "start": 162,
                        "end": 322,
                        "hmmStart": 1,
                        "hmmEnd": 166,
                        "hmmLength": 166,
                        "evalue": 5.9e-71,
                        "score": 239.7,
                        "location-fragments": [
                            {"start": 162, "end": 322, "dc-status": "CONTINUOUS"}
                        ],
                        "hmmBounds": "COMPLETE",
                        "envelopeStart": 157,
                        "envelopeEnd": 322,
                    }
                ],
                "source": "CATH-FunFam",
            },
            {
                "signature": {
                    "accession": "PS00071",
                    "name": "GAPDH",
                    "description": "Glyceraldehyde 3-phosphate dehydrogenase active site",
                    "type": "Conserved_site",
                    "signatureLibraryRelease": {
                        "library": "PROSITE patterns",
                        "version": "2026_01",
                    },
                    "entry": {
                        "accession": "IPR020830",
                        "name": "GlycerAld_3-P_DH_AS",
                        "description": "Glyceraldehyde 3-phosphate dehydrogenase, active site",
                        "type": "Active_site",
                        "parent": None,
                    },
                },
                "model-ac": "PS00071",
                "locations": [
                    {
                        "start": 156,
                        "end": 163,
                        "cigarAlignment": "6M1I1M",
                        "location-fragments": [
                            {"start": 156, "end": 163, "dc-status": "CONTINUOUS"}
                        ],
                    }
                ],
                "source": "PROSITE patterns",
            },
            {
                "signature": {
                    "accession": "SSF55347",
                    "name": None,
                    "description": "Glyceraldehyde-3-phosphate dehydrogenase-like, C-terminal domain",
                    "type": "Homologous_superfamily",
                    "signatureLibraryRelease": {
                        "library": "SUPERFAMILY",
                        "version": "1.75",
                    },
                    "entry": {
                        "accession": "IPR064897",
                        "name": "DapB-like_C_sf",
                        "description": "4-hydroxy-tetrahydrodipicolinate reductase-like, C-terminal domain superfamily",
                        "type": "Homologous_superfamily",
                        "parent": None,
                    },
                },
                "model-ac": "0046978",
                "locations": [
                    {
                        "start": 158,
                        "end": 321,
                        "evalue": 2.83e-67,
                        "hmmLength": 169,
                        "location-fragments": [
                            {"start": 158, "end": 321, "dc-status": "CONTINUOUS"}
                        ],
                    }
                ],
                "source": "SUPERFAMILY",
            },
            {
                "signature": {
                    "accession": "SSF51735",
                    "name": None,
                    "description": "NAD(P)-binding Rossmann-fold domains",
                    "type": "Homologous_superfamily",
                    "signatureLibraryRelease": {
                        "library": "SUPERFAMILY",
                        "version": "1.75",
                    },
                    "entry": {
                        "accession": "IPR036291",
                        "name": "NAD(P)-bd_dom_sf",
                        "description": "NAD(P)-binding domain superfamily",
                        "type": "Homologous_superfamily",
                        "parent": None,
                    },
                },
                "model-ac": "0047742",
                "locations": [
                    {
                        "start": 1,
                        "end": 177,
                        "evalue": 1.18e-58,
                        "hmmLength": 191,
                        "location-fragments": [
                            {"start": 1, "end": 177, "dc-status": "CONTINUOUS"}
                        ],
                    }
                ],
                "source": "SUPERFAMILY",
            },
            {
                "signature": {
                    "accession": "TIGR01534",
                    "name": "GAPDH-I",
                    "description": "glyceraldehyde-3-phosphate dehydrogenase, type I",
                    "type": "Family",
                    "signatureLibraryRelease": {
                        "library": "NCBIFAM",
                        "version": "20.0",
                    },
                    "entry": {
                        "accession": "IPR006424",
                        "name": "Glyceraldehyde-3-P_DH_1",
                        "description": "Glyceraldehyde-3-phosphate dehydrogenase, type I",
                        "type": "Family",
                        "parent": "IPR020831",
                    },
                },
                "model-ac": "TIGR01534",
                "score": 419.6,
                "evalue": 2.8e-122,
                "locations": [
                    {
                        "start": 4,
                        "end": 331,
                        "hmmStart": 1,
                        "hmmEnd": 329,
                        "hmmLength": 330,
                        "evalue": 3.1e-122,
                        "score": 419.4,
                        "location-fragments": [
                            {"start": 4, "end": 331, "dc-status": "CONTINUOUS"}
                        ],
                        "hmmBounds": "N_TERMINAL_COMPLETE",
                        "envelopeStart": 4,
                        "envelopeEnd": 332,
                    }
                ],
                "source": "NCBIFAM",
            },
            {
                "signature": {
                    "accession": "SM00846",
                    "name": "Gp_dh_N",
                    "description": "Glyceraldehyde 3-phosphate dehydrogenase, NAD binding domain",
                    "type": "Domain",
                    "signatureLibraryRelease": {"library": "SMART", "version": "9.0"},
                    "entry": {
                        "accession": "IPR020828",
                        "name": "GlycerAld_3-P_DH_NAD(P)-bd",
                        "description": "Glyceraldehyde 3-phosphate dehydrogenase, NAD(P) binding domain",
                        "type": "Domain",
                        "parent": None,
                    },
                },
                "model-ac": "SM00846",
                "score": 305.4,
                "evalue": 4.1e-87,
                "locations": [
                    {
                        "start": 3,
                        "end": 158,
                        "hmmStart": 1,
                        "hmmEnd": 183,
                        "hmmLength": 183,
                        "evalue": 4.1e-87,
                        "score": 305.4,
                        "location-fragments": [
                            {"start": 3, "end": 158, "dc-status": "CONTINUOUS"}
                        ],
                        "hmmBounds": "COMPLETE",
                    }
                ],
                "source": "SMART",
            },
            {
                "signature": {
                    "accession": "TIGR01534",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "17.0",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 4,
                        "end": 332,
                        "location-fragments": [
                            {"start": 4, "end": 332, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.99992085,
                    }
                ],
                "source": "InterPro-N",
            },
            {
                "signature": {
                    "accession": "PF02800",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "37.3",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 163,
                        "end": 320,
                        "location-fragments": [
                            {"start": 163, "end": 320, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.99999183,
                    }
                ],
                "source": "InterPro-N",
            },
            {
                "signature": {
                    "accession": "PF00044",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "37.3",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 3,
                        "end": 108,
                        "location-fragments": [
                            {"start": 3, "end": 108, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.99998176,
                    }
                ],
                "source": "InterPro-N",
            },
            {
                "signature": {
                    "accession": "PR00078",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "42.0",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 115,
                        "end": 128,
                        "location-fragments": [
                            {"start": 115, "end": 128, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.9997654,
                    },
                    {
                        "start": 152,
                        "end": 170,
                        "location-fragments": [
                            {"start": 152, "end": 170, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.99980533,
                    },
                    {
                        "start": 179,
                        "end": 195,
                        "location-fragments": [
                            {"start": 179, "end": 195, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.9999727,
                    },
                    {
                        "start": 235,
                        "end": 252,
                        "location-fragments": [
                            {"start": 235, "end": 252, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.99985856,
                    },
                    {
                        "start": 275,
                        "end": 290,
                        "location-fragments": [
                            {"start": 275, "end": 290, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.99996096,
                    },
                ],
                "source": "InterPro-N",
            },
            {
                "signature": {
                    "accession": "SM00846",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "9.0",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 3,
                        "end": 158,
                        "location-fragments": [
                            {"start": 3, "end": 158, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.9999982,
                    }
                ],
                "source": "InterPro-N",
            },
            {
                "signature": {
                    "accession": "PTHR43148",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "19.0",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 2,
                        "end": 338,
                        "location-fragments": [
                            {"start": 2, "end": 338, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.9994482,
                    }
                ],
                "source": "InterPro-N",
            },
            {
                "signature": {
                    "accession": "cd18126",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "3.21",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 158,
                        "end": 323,
                        "location-fragments": [
                            {"start": 158, "end": 323, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.99997944,
                    }
                ],
                "source": "InterPro-N",
            },
            {
                "signature": {
                    "accession": "cd05214",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "3.21",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 3,
                        "end": 157,
                        "location-fragments": [
                            {"start": 3, "end": 157, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.9991242,
                    }
                ],
                "source": "InterPro-N",
            },
            {
                "signature": {
                    "accession": "PIRSF000149",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "3.10",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 1,
                        "end": 340,
                        "location-fragments": [
                            {"start": 1, "end": 340, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.99996567,
                    }
                ],
                "source": "InterPro-N",
            },
            {
                "signature": {
                    "accession": "PS00071",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "2025_01",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 156,
                        "end": 163,
                        "location-fragments": [
                            {"start": 156, "end": 163, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.99995863,
                    }
                ],
                "source": "InterPro-N",
            },
            {
                "signature": {
                    "accession": "SSF51735",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "1.75",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 1,
                        "end": 180,
                        "location-fragments": [
                            {"start": 1, "end": 180, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.9998462,
                    }
                ],
                "source": "InterPro-N",
            },
            {
                "signature": {
                    "accession": "SSF55347",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "1.75",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 158,
                        "end": 321,
                        "location-fragments": [
                            {"start": 158, "end": 321, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.99985343,
                    }
                ],
                "source": "InterPro-N",
            },
            {
                "signature": {
                    "accession": "G3DSA:3.40.50.720",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "4.3.0",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 3,
                        "end": 332,
                        "location-fragments": [
                            {"start": 3, "end": 332, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.99995095,
                    }
                ],
                "source": "InterPro-N",
            },
        ],
    },
    {
        "md5": "1151C9D365EC1251942B41AF9C5E8B47",
        "matches": [
            {
                "signature": {
                    "accession": "PF07617",
                    "name": "DUF1579",
                    "description": "Protein of unknown function (DUF1579)",
                    "type": "Domain",
                    "signatureLibraryRelease": {"library": "Pfam", "version": "38.2"},
                    "entry": {
                        "accession": "IPR011473",
                        "name": "DUF1579",
                        "description": "Protein of unknown function DUF1579",
                        "type": "Family",
                        "parent": None,
                    },
                },
                "model-ac": "PF07617",
                "score": 62.7,
                "evalue": 1.2e-13,
                "locations": [
                    {
                        "start": 1,
                        "end": 88,
                        "hmmStart": 67,
                        "hmmEnd": 155,
                        "hmmLength": 155,
                        "evalue": 1.3e-13,
                        "score": 62.6,
                        "location-fragments": [
                            {"start": 1, "end": 88, "dc-status": "CONTINUOUS"}
                        ],
                        "hmmBounds": "C_TERMINAL_COMPLETE",
                        "envelopeStart": 1,
                        "envelopeEnd": 88,
                    }
                ],
                "source": "Pfam",
            },
            {
                "signature": {
                    "accession": "SSF50814",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "1.75",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 4,
                        "end": 88,
                        "location-fragments": [
                            {"start": 4, "end": 88, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.9978031,
                    }
                ],
                "source": "InterPro-N",
            },
            {
                "signature": {
                    "accession": "G3DSA:2.40.128.20",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "4.3.0",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 4,
                        "end": 88,
                        "location-fragments": [
                            {"start": 4, "end": 88, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.9574764,
                    }
                ],
                "source": "InterPro-N",
            },
        ],
    },
    {
        "md5": "118ED87201FCD525827B2D2B42E1CB78",
        "matches": [
            {
                "signature": {
                    "accession": "G3DSA:3.30.1330.60",
                    "name": None,
                    "description": "OmpA-like domain",
                    "type": "Homologous_superfamily",
                    "signatureLibraryRelease": {
                        "library": "CATH-Gene3D",
                        "version": "4.3.0",
                    },
                    "entry": {
                        "accession": "IPR036737",
                        "name": "OmpA-like_sf",
                        "description": "OmpA-like domain superfamily",
                        "type": "Homologous_superfamily",
                        "parent": None,
                    },
                },
                "model-ac": "3khnB00",
                "score": 38.9,
                "evalue": 2.4e-09,
                "locations": [
                    {
                        "start": 157,
                        "end": 312,
                        "hmmStart": 10,
                        "hmmEnd": 158,
                        "hmmLength": 174,
                        "evalue": 3.5e-09,
                        "score": 38.4,
                        "location-fragments": [
                            {"start": 157, "end": 312, "dc-status": "CONTINUOUS"}
                        ],
                        "hmmBounds": "INCOMPLETE",
                        "envelopeStart": 157,
                        "envelopeEnd": 312,
                    }
                ],
                "source": "CATH-Gene3D",
            },
            {
                "signature": {
                    "accession": "mobidb-lite",
                    "name": "disorder_prediction",
                    "description": "Consensus disorder prediction",
                    "type": "Region",
                    "signatureLibraryRelease": {
                        "library": "MobiDB-lite",
                        "version": "4.0",
                    },
                    "entry": None,
                },
                "model-ac": "mobidb-lite",
                "locations": [
                    {
                        "start": 1,
                        "end": 60,
                        "location-fragments": [
                            {"start": 1, "end": 60, "dc-status": "CONTINUOUS"}
                        ],
                        "sequence-feature": None,
                    }
                ],
                "source": "MobiDB-lite",
            },
            {
                "signature": {
                    "accession": "PF13441",
                    "name": "Gly-zipper_YMGG",
                    "description": "YMGG-like Gly-zipper",
                    "type": "Domain",
                    "signatureLibraryRelease": {"library": "Pfam", "version": "38.2"},
                    "entry": {
                        "accession": "IPR027367",
                        "name": "Gly-zipper_YMGG",
                        "description": "YMGG-like Gly-zipper",
                        "type": "Domain",
                        "parent": None,
                    },
                },
                "model-ac": "PF13441",
                "score": 29.6,
                "evalue": 0.0018,
                "locations": [
                    {
                        "start": 86,
                        "end": 157,
                        "hmmStart": 5,
                        "hmmEnd": 71,
                        "hmmLength": 73,
                        "evalue": 0.003,
                        "score": 28.9,
                        "location-fragments": [
                            {"start": 86, "end": 157, "dc-status": "CONTINUOUS"}
                        ],
                        "hmmBounds": "INCOMPLETE",
                        "envelopeStart": 80,
                        "envelopeEnd": 159,
                    }
                ],
                "source": "Pfam",
            },
            {
                "signature": {
                    "accession": "SSF103088",
                    "name": None,
                    "description": "OmpA-like",
                    "type": "Homologous_superfamily",
                    "signatureLibraryRelease": {
                        "library": "SUPERFAMILY",
                        "version": "1.75",
                    },
                    "entry": {
                        "accession": "IPR036737",
                        "name": "OmpA-like_sf",
                        "description": "OmpA-like domain superfamily",
                        "type": "Homologous_superfamily",
                        "parent": None,
                    },
                },
                "model-ac": "0051776",
                "locations": [
                    {
                        "start": 189,
                        "end": 309,
                        "evalue": 4.58e-08,
                        "hmmLength": 134,
                        "location-fragments": [
                            {"start": 189, "end": 309, "dc-status": "CONTINUOUS"}
                        ],
                    }
                ],
                "source": "SUPERFAMILY",
            },
            {
                "signature": {
                    "accession": "TMhelix_in-to-out",
                    "name": None,
                    "description": "Transmembrane alpha helix (in-to-out)",
                    "type": "Region",
                    "signatureLibraryRelease": {"library": "TMbed", "version": "1.0.2"},
                    "entry": None,
                },
                "model-ac": "TMhelix_in-to-out",
                "locations": [
                    {
                        "start": 110,
                        "end": 128,
                        "location-fragments": [
                            {"start": 110, "end": 128, "dc-status": "CONTINUOUS"}
                        ],
                    },
                    {
                        "start": 147,
                        "end": 152,
                        "location-fragments": [
                            {"start": 147, "end": 152, "dc-status": "CONTINUOUS"}
                        ],
                    },
                ],
                "source": "TMbed",
            },
            {
                "signature": {
                    "accession": "TMhelix_out-to-in",
                    "name": None,
                    "description": "Transmembrane alpha helix (out-to-in)",
                    "type": "Region",
                    "signatureLibraryRelease": {"library": "TMbed", "version": "1.0.2"},
                    "entry": None,
                },
                "model-ac": "TMhelix_out-to-in",
                "locations": [
                    {
                        "start": 140,
                        "end": 145,
                        "location-fragments": [
                            {"start": 140, "end": 145, "dc-status": "CONTINUOUS"}
                        ],
                    }
                ],
                "source": "TMbed",
            },
            {
                "signature": {
                    "accession": "PF00691",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "37.3",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 207,
                        "end": 295,
                        "location-fragments": [
                            {"start": 207, "end": 295, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.9973394,
                    }
                ],
                "source": "InterPro-N",
            },
            {
                "signature": {
                    "accession": "SSF103088",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "1.75",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 201,
                        "end": 309,
                        "location-fragments": [
                            {"start": 201, "end": 309, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.99966717,
                    }
                ],
                "source": "InterPro-N",
            },
            {
                "signature": {
                    "accession": "G3DSA:3.30.1330.60",
                    "name": None,
                    "description": None,
                    "type": None,
                    "signatureLibraryRelease": {
                        "library": "InterPro-N",
                        "version": "4.3.0",
                    },
                    "entry": None,
                },
                "model-ac": None,
                "locations": [
                    {
                        "start": 164,
                        "end": 311,
                        "location-fragments": [
                            {"start": 164, "end": 311, "dc-status": "CONTINUOUS"}
                        ],
                        "score": 0.9993629,
                    }
                ],
                "source": "InterPro-N",
            },
        ],
    },
    {
        "md5": "11831DB93C4E12AC6A98AD2DBFA4B64D",
        "matches": [
            {
                "signature": {
                    "accession": "NON_CYTOPLASMIC_DOMAIN",
                    "name": None,
                    "description": "Non cytoplasmic domain",
                    "type": "Region",
                    "signatureLibraryRelease": {
                        "library": "Phobius",
                        "version": "1.01",
                    },
                    "entry": None,
                },
                "model-ac": "NON_CYTOPLASMIC_DOMAIN",
                "locations": [
                    {
                        "start": 1,
                        "end": 5,
                        "location-fragments": [
                            {"start": 1, "end": 5, "dc-status": "CONTINUOUS"}
                        ],
                    }
                ],
                "source": "Phobius",
            },
            {
                "signature": {
                    "accession": "TRANSMEMBRANE",
                    "name": None,
                    "description": "Transmembrane region",
                    "type": "Region",
                    "signatureLibraryRelease": {
                        "library": "Phobius",
                        "version": "1.01",
                    },
                    "entry": None,
                },
                "model-ac": "TRANSMEMBRANE",
                "locations": [
                    {
                        "start": 6,
                        "end": 30,
                        "location-fragments": [
                            {"start": 6, "end": 30, "dc-status": "CONTINUOUS"}
                        ],
                    }
                ],
                "source": "Phobius",
            },
            {
                "signature": {
                    "accession": "CYTOPLASMIC_DOMAIN",
                    "name": None,
                    "description": "Cytoplasmic domain",
                    "type": "Region",
                    "signatureLibraryRelease": {
                        "library": "Phobius",
                        "version": "1.01",
                    },
                    "entry": None,
                },
                "model-ac": "CYTOPLASMIC_DOMAIN",
                "locations": [
                    {
                        "start": 31,
                        "end": 61,
                        "location-fragments": [
                            {"start": 31, "end": 61, "dc-status": "CONTINUOUS"}
                        ],
                    }
                ],
                "source": "Phobius",
            },
            {
                "signature": {
                    "accession": "TMhelix_out-to-in",
                    "name": None,
                    "description": "Transmembrane alpha helix (out-to-in)",
                    "type": "Region",
                    "signatureLibraryRelease": {"library": "TMbed", "version": "1.0.2"},
                    "entry": None,
                },
                "model-ac": "TMhelix_out-to-in",
                "locations": [
                    {
                        "start": 4,
                        "end": 29,
                        "location-fragments": [
                            {"start": 4, "end": 29, "dc-status": "CONTINUOUS"}
                        ],
                    }
                ],
                "source": "TMbed",
            },
        ],
    },
]
single_responses = {
    200: {
        "description": "Success",
        "content": {"application/json": {"example": matches[0]}},
    }
}
batch_responses = {
    200: {
        "description": "Success",
        "content": {
            "application/json": {"example": [{**m, "found": True} for m in matches]}
        },
    }
}
