import json


def india_only_search_query(event):
    """
    Generate Elasticsearch query for Indian cyber threats with optional user query.
    
    Args:
        event (dict): Dictionary containing:
            - query (str, optional): Additional search term
            - size (int): Number of results per page
            - skip (int): Number of results to skip for pagination
            
    Returns:
        dict: Elasticsearch query dictionary
    """
    # Indian context keywords
    indian_context = "India Indian South Asia SAARC Delhi Mumbai Bangalore Bengaluru Hyderabad Chennai Kolkata Pune Ahmedabad Jaipur Surat Lucknow Kanpur Nagpur Patna Indore Thane Bhopal Maharashtra Uttar Pradesh Karnataka Tamil Nadu Gujarat Rajasthan Andhra Pradesh Telangana Kerala West Bengal Bihar Punjab Haryana CERT-In NCIIPC NIC MEITY DRDO Indian Government GoI PSU ISRO BARC NTPC ONGC IOCL BSNL SBI RBI Indian Railways"
    indian_indicators = ".in gov.in nic.in ac.in edu.in res.in india bharat indian sarkari"
    
    # Base query structure
    base_query = {
        "query": {
            "bool": {
                "must": [
                    {
                        "nested": {
                            "path": "threat_info",
                            "query": {
                                "match_all": {}
                            }
                        }
                    },
                    {
                        "bool": {
                            "should": [
                                {
                                    "multi_match": {
                                        "query": indian_context,
                                        "fields": [
                                            "content.title^3",
                                            "content.summary^2",
                                            "content.keywords^2",
                                            "metadata.tags.text"
                                        ],
                                        "type": "best_fields",
                                        "operator": "OR",
                                        "boost": 2
                                    }
                                }
                            ],
                            "minimum_should_match": 1
                        }
                    }
                ],
                "should": [
                    {
                        "nested": {
                            "path": "threat_info.indicators",
                            "query": {
                                "match": {
                                    "threat_info.indicators.value.text": {
                                        "query": indian_indicators,
                                        "operator": "OR",
                                        "boost": 3
                                    }
                                }
                            }
                        }
                    },
                    {
                        "nested": {
                            "path": "threat_info",
                            "query": {
                                "match": {
                                    "threat_info.category.text": {
                                        "query": "government infrastructure financial defense military intelligence",
                                        "operator": "OR",
                                        "boost": 2
                                    }
                                }
                            }
                        }
                    },
                    {
                        "match": {
                            "metadata.language": {
                                "query": "en",
                                "boost": 1.2
                            }
                        }
                    },
                    {
                        "terms": {
                            "metadata.source_type": [
                                "news",
                                "threat_report",
                                "security_advisory",
                                "incident_report"
                            ]
                        }
                    },
                    {
                        "nested": {
                            "path": "threat_info",
                            "query": {
                                "terms": {
                                    "threat_info.severity": [
                                        "high",
                                        "critical"
                                    ]
                                }
                            },
                            "boost": 1.5
                        }
                    }
                ]
            }
        },
        "sort": [
            {
                "_score": {
                    "order": "desc"
                }
            },
            {
                "created_at": {
                    "order": "desc"
                }
            }
        ],
        "size": event.get("size", 20),
        "from": event.get("skip", 0),
        "highlight": {
            "pre_tags": ["<em>"],
            "post_tags": ["</em>"],
            "fields": {
                "content.title": {},
                "content.summary": {},
                "content.keywords": {},
                "metadata.tags.text": {},
                "threat_info.indicators.value.text": {},
                "threat_info.category.text": {},
                "threat_info.threat_type.text": {}
            }
        }
    }
    
    # If additional search term is provided, add it to the query
    if event.get("query") and len(event["query"]) > 0:
        base_query["query"]["bool"]["must"].append({
            "bool": {
                "should": [
                    {
                        "multi_match": {
                            "query": event["query"],
                            "fields": [
                                "content.keywords^3",
                                "content.summary^2",
                                "content.title^3",
                                "source.name^2",
                                "metadata.author.text",
                                "metadata.tags.text"
                            ],
                            "type": "best_fields",
                            "operator": "or",
                            "fuzziness": "AUTO"
                        }
                    },
                    {
                        "nested": {
                            "path": "threat_info",
                            "query": {
                                "bool": {
                                    "should": [
                                        {
                                            "match": {
                                                "threat_info.category.text": {
                                                    "query": event["query"],
                                                    "boost": 2
                                                }
                                            }
                                        },
                                        {
                                            "match": {
                                                "threat_info.threat_type.text": {
                                                    "query": event["query"],
                                                    "boost": 2
                                                }
                                            }
                                        },
                                        {
                                            "match": {
                                                "threat_info.attack_vector.text": {
                                                    "query": event["query"],
                                                    "boost": 2
                                                }
                                            }
                                        }
                                    ]
                                }
                            }
                        }
                    },
                    {
                        "nested": {
                            "path": "threat_info.indicators",
                            "query": {
                                "match": {
                                    "threat_info.indicators.value.text": {
                                        "query": event["query"]
                                    }
                                }
                            }
                        }
                    }
                ]
            }
        })

    return base_query


def search_query_v2(event):
    # Base data structure
    data = {
        "index_name": "threat_data_2024",
        "sort_query": [],
        "size": 5,
        "from": 0
    }

    # IOC filter that will always be included
    ioc_filter = {
        "bool": {
            "should": [
                {"exists": {"field": "exploratory_threat_analysis.iocs.url"}},
                {"exists": {"field": "exploratory_threat_analysis.iocs.domain"}},
                {"exists": {"field": "exploratory_threat_analysis.iocs.email"}},
                {"exists": {"field": "exploratory_threat_analysis.iocs.md5"}},
                {"exists": {"field": "exploratory_threat_analysis.iocs.sha1"}},
                {"exists": {"field": "exploratory_threat_analysis.iocs.sha256"}},
                {"exists": {"field": "exploratory_threat_analysis.iocs.sha512"}},
                {"exists": {"field": "exploratory_threat_analysis.iocs.ipv4"}}
            ],
            "minimum_should_match": 1
        }
    }

    # Severity boost
    severity_boost = {
        "term": {
            "threat_info.severity": {
                "value": "High",  # You can adjust this value based on your severity levels
                "boost": 2  # Boost factor for high severity
            }
        }
    }

    # Check if query exists in event
    if event.get('query'):
        # Include both search query, IOC filter, and severity boost
        data["search_query"] = {
            "bool": {
                "must": [
                    {
                        "query_string": {
                            "query": event['query'],
                            "fields": [
                                "content.title^3",
                                "content.summary^2",
                                "raw_text",
                                "metadata.tags",
                                "source.name",
                                "exploratory_threat_analysis.threat_analysis.primary_category"
                            ],
                            "default_operator": "AND"
                        }
                    }
                ],
                "should": [
                    ioc_filter,
                    severity_boost
                ],
                "minimum_should_match": 1  # At least one of the should clauses must match
            }
        }
    else:
        # Only include IOC filter with wildcard and severity boost
        data["search_query"] = {
            "bool": {
                "must": [
                    {
                        "query_string": {
                            "query": "*",
                            "fields": [
                                "content.title",
                                "content.summary",
                                "raw_text"
                            ]
                        }
                    }
                ],
                "should": [
                    ioc_filter,
                    severity_boost
                ],
                "minimum_should_match": 1  # At least one of the should clauses must match
            }
        }

    # print("Query", data)
    return data


def get_document_by_id(doc_id):
    data = {
        "index_name": "threat_data_2024",
        "search_query": {
            "bool": {
                "must": [
                    {
                        "term": {
                            "id": doc_id
                        }
                    }
                ]
            }
        },
        "size": 1  # Since we're looking for a single document
    }
    
    return data

def search_query(event):
    """
    Generate Elasticsearch query based on input parameters.
    
    Args:
        event (dict): Dictionary containing:
            - query (str, optional): Search term
            - size (int): Number of results per page
            - skip (int): Number of results to skip for pagination
            
    Returns:
        dict: Elasticsearch query
    """
    # Base query that always checks for threat_info existence
    base_query = {
        "query": {
            "bool": {
                "must": [
                    {
                        "nested": {
                            "path": "threat_info",
                            "query": {
                                "match_all": {}
                            }
                        }
                    }
                ]
            }
        },
        "sort": [
            {
                "created_at": {
                    "order": "desc"
                }
            }
        ],
        "size": event.get("size", 10),
        "from": event.get("skip", 0)
    }
    
    # If search term is provided, add full-text search capabilities
    if event.get("query") and len(event["query"]) > 0:
        # Add text search to must clause
        base_query["query"]["bool"]["must"].append({
            "bool": {
                "should": [
                    {
                        "multi_match": {
                            "query": event["query"],
                            "fields": [
                                "content.keywords^3",
                                "content.summary^2",
                                "content.title^3",
                                "source.name^2",
                                "metadata.author.text",
                                "metadata.tags.text"
                            ],
                            "type": "best_fields",
                            "operator": "or",
                            "fuzziness": "AUTO"
                        }
                    },
                    {
                        "nested": {
                            "path": "threat_info",
                            "query": {
                                "bool": {
                                    "should": [
                                        {
                                            "match": {
                                                "threat_info.category.text": {
                                                    "query": event["query"],
                                                    "boost": 2
                                                }
                                            }
                                        },
                                        {
                                            "match": {
                                                "threat_info.threat_type.text": {
                                                    "query": event["query"],
                                                    "boost": 2
                                                }
                                            }
                                        },
                                        {
                                            "match": {
                                                "threat_info.attack_vector.text": {
                                                    "query": event["query"],
                                                    "boost": 2
                                                }
                                            }
                                        }
                                    ]
                                }
                            }
                        }
                    },
                    {
                        "nested": {
                            "path": "threat_info.indicators",
                            "query": {
                                "match": {
                                    "threat_info.indicators.value.text": {
                                        "query": event["query"]
                                    }
                                }
                            }
                        }
                    }
                ]
            }
        })
        
        # Add score-based sorting as primary sort
        base_query["sort"].insert(0, {
            "_score": {
                "order": "desc"
            }
        })
        
        # Add highlighting for search results
        base_query["highlight"] = {
            "pre_tags": ["<em>"],
            "post_tags": ["</em>"],
            "fields": {
                "content.keywords": {},
                "content.summary": {},
                "content.title": {},
                "source.name": {},
                "metadata.author.text": {},
                "metadata.tags.text": {},
                "threat_info.category.text": {},
                "threat_info.threat_type.text": {},
                "threat_info.attack_vector.text": {},
                "threat_info.indicators.value.text": {}
            }
        }
    
    return base_query